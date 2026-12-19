# EJEMPLO ILUSTRATIVO (UC-11): BOCETO sin ejecutar. Ruta en el juego: tests/v2/test_jump_three_inputs_and_land.gd
# Suite fina: carga el escenario (datos) y ejecuta cada paso con el scene runner de GdUnit4.
# API verificada: scene_runner, simulate_action_pressed/release, await_input_processed, simulate_frames,
# invoke, get_property, await_signal. Supuestos sin verificar: que jump_arena.gd exponga get_state() y
# la propiedad `world` (con las señales air_jump_performed y landed), y que funcione en headless.
extends GdUnitTestSuite

const SCENARIO_PATH := "res://tests/v2/scenarios/jump_three_inputs_and_land.json"

var _totals := {"air_jump_performed": 0, "landed": 0}

func _on_air_jump() -> void:
	_totals["air_jump_performed"] += 1

func _on_landed() -> void:
	_totals["landed"] += 1

func test_jump_three_inputs_and_land() -> void:
	var scenario: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(SCENARIO_PATH))
	var delta_ms: int = scenario["fixed_delta_ms"]
	var tol: float = scenario["tolerance"]["vertical_velocity"]
	var runner := scene_runner(scenario["scene"])
	var world = runner.get_property("world")
	world.air_jump_performed.connect(_on_air_jump)
	world.landed.connect(_on_landed)

	var initial: Dictionary = runner.invoke("get_state")
	assert_bool(initial["on_ground"]).is_equal(scenario["initial_state"]["on_ground"])
	var previous_vy: float = initial["vertical_velocity"]

	for step in scenario["steps"]:
		match step["action"]:
			"jump":
				runner.simulate_action_pressed("jump")
				await runner.await_input_processed()
				runner.simulate_action_release("jump")
				await runner.simulate_frames(step["frames_after"], delta_ms)
			"wait_signal":
				await runner.await_signal(step["signal"], [], step["timeout_ms"])
		var state: Dictionary = runner.invoke("get_state")
		_check_step(step, state, previous_vy, tol)
		previous_vy = state["vertical_velocity"]
		print(JSON.stringify({"v2_trace": scenario["name"], "step": step["id"],
				"label": step["label"], "state": state, "signals": _totals}))

func _check_step(step: Dictionary, state: Dictionary, previous_vy: float, tol: float) -> void:
	var exp: Dictionary = step["expect"]
	var ctx := "paso %d (%s)" % [step["id"], step["label"]]
	assert_bool(state["on_ground"]).override_failure_message(ctx).is_equal(exp["on_ground"])
	assert_int(state["air_jumps_used"]).override_failure_message(ctx).is_equal(exp["air_jumps_used"])
	if exp.has("vertical_velocity_gt"):
		assert_float(state["vertical_velocity"]).override_failure_message(ctx).is_greater(exp["vertical_velocity_gt"])
	if exp.get("vertical_velocity_not_above_previous", false):
		assert_float(state["vertical_velocity"]).override_failure_message(ctx).is_less_equal(previous_vy + tol)
	for sig in step["signal_totals"]:
		assert_int(_totals[sig]).override_failure_message(ctx + " señal " + sig).is_equal(step["signal_totals"][sig])
