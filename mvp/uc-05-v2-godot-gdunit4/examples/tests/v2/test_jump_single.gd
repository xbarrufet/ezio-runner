# EJEMPLO ILUSTRATIVO (UC-05). Ruta en el juego: tests/v2/test_jump_single.gd
# BOCETO sin ejecutar, escrito con la API de GdUnit4 verificada en el plan (scene_runner,
# simulate_action_*, await_input_processed, simulate_frames, await_signal, get_property/invoke).
# Suite fina por escenario: carga los datos y los ejecuta. `runtest.sh -a` selecciona directorios
# o suites, no tests sueltos. NO esta verificado que funcione en modo headless.
class_name TestJumpSingle
extends GdUnitTestSuite

const SCENARIO := "res://tests/v2/scenarios/jump_single.json"


func test_jump_single() -> void:
	var data: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(SCENARIO))
	var runner := scene_runner(data["scene"])
	var delta_ms: int = data["delta_ms"]
	var tol: float = data["tolerance"]

	for step in data["steps"]:
		# Patron de paso del plan:
		# simulate_action_pressed -> await_input_processed -> simulate_frames
		# -> leer get_state() -> asertar con tolerancia -> imprimir traza JSON.
		if step["action"] != null:
			runner.simulate_action_pressed(step["action"])
			await runner.await_input_processed()
			await runner.simulate_frames(step["frames"], delta_ms)
			runner.simulate_action_release(step["action"])
			await runner.await_input_processed()
		elif step.has("wait_signal"):
			# Esperar el aterrizaje con la senal, no con un numero fijo de fotogramas.
			await runner.await_signal(step["wait_signal"], [], step["timeout_ms"])
		else:
			await runner.simulate_frames(step["frames"], delta_ms)

		var state: Dictionary = runner.invoke("get_state")
		_trace(data["scenario"], step["name"], state)
		_assert_expect(step["expect"], state, tol)


func _assert_expect(expect: Dictionary, state: Dictionary, tol: float) -> void:
	for key in expect:
		match key:
			"vertical_velocity_sign":
				var vy: float = state["vertical_velocity"]
				if expect[key] == "positive":
					assert_float(vy).is_greater(tol)
			_:
				assert_that(state[key]).is_equal(expect[key])


# Una linea JSON por paso; run.sh las filtra por el prefijo y las guarda como evidencia.
func _trace(scenario: String, step_name: String, state: Dictionary) -> void:
	print("V2TRACE " + JSON.stringify({
		"scenario": scenario,
		"step": step_name,
		"state": state,
	}))
