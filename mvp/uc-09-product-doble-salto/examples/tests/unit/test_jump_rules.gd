# EJEMPLO ILUSTRATIVO (UC-09): BOCETO sin ejecutar. Ruta en el juego: tests/unit/test_jump_rules.gd
# Tests V1 de la regla del segundo salto (GdUnit4).
extends GdUnitTestSuite

var _rules: JumpRules
var _signals := 0

func _count_air_jump() -> void:
	_signals += 1

func before_test() -> void:
	var data := MovementData.new()
	data.jump_velocity = 9.5
	data.max_air_jumps = 1
	_rules = JumpRules.new(data)
	_signals = 0
	_rules.air_jump_performed.connect(_count_air_jump)

func test_segundo_salto_valido() -> void:
	_rules.press_jump()
	_rules.press_jump()
	assert_int(_rules.air_jumps_used).is_equal(1)
	assert_int(_signals).is_equal(1)

func test_tercer_salto_rechazado() -> void:
	_rules.press_jump()
	_rules.press_jump()
	_rules.press_jump()
	assert_int(_rules.air_jumps_used).is_equal(1)
	assert_int(_signals).is_equal(1)

func test_saltos_restablecidos_al_aterrizar() -> void:
	_rules.press_jump()
	_rules.press_jump()
	_rules.land()
	_rules.press_jump()
	assert_bool(_rules.on_ground).is_false()
	assert_int(_rules.air_jumps_used).is_equal(0)

func test_caida_sin_salto_inicial() -> void:
	_rules.walked_off_edge()
	_rules.press_jump()
	assert_int(_rules.air_jumps_used).is_equal(0)
	assert_int(_signals).is_equal(0)
