# EJEMPLO ILUSTRATIVO (UC-09): BOCETO sin ejecutar. Ruta en el juego: game/scripts/movement/jump_rules.gd
# Reglas del salto: logica pura del mundo, sin referencias a la vista.
class_name JumpRules
extends RefCounted

signal air_jump_performed
signal landed

var data: MovementData
var air_jumps_used := 0
var on_ground := true
var jumped_from_ground := false   # false tras una caida sin salto inicial
var vertical_velocity := 0.0

func _init(movement_data: MovementData) -> void:
	data = movement_data

func press_jump() -> void:
	if on_ground:
		vertical_velocity = data.jump_velocity
		on_ground = false
		jumped_from_ground = true
	elif jumped_from_ground and air_jumps_used < data.max_air_jumps:
		air_jumps_used += 1
		vertical_velocity = data.jump_velocity
		air_jump_performed.emit()
	# en cualquier otro caso la pulsacion se ignora

func walked_off_edge() -> void:
	on_ground = false
	jumped_from_ground = false

func land() -> void:
	on_ground = true
	air_jumps_used = 0
	jumped_from_ground = false
	vertical_velocity = 0.0
	landed.emit()

func get_state() -> Dictionary:
	return {
		"air_jumps_used": air_jumps_used,
		"vertical_velocity": vertical_velocity,
		"on_ground": on_ground,
	}
