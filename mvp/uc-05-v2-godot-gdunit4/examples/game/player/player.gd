# EJEMPLO ILUSTRATIVO (UC-05). Ruta en el juego: game/player/player.gd
# BOCETO sin ejecutar. Solo se muestra lo que el spike anade o necesita: API de lectura
# `get_state()` y las senales `air_jump_performed` y `landed`. Los valores salen de un Resource
# (game/data/movement_config.tres), nunca como cifras sueltas. La accion `jump` debe existir en el InputMap.
extends CharacterBody3D

signal air_jump_performed   # Se emite al hacer un salto en el aire (aun no existe en baseline; llega con el doble salto).
signal landed               # Se emite al pasar de aire a suelo.

@export var config: Resource   # MovementConfig: velocidad, impulso de salto, gravedad, saltos maximos

var jumps_used: int = 0
var _was_on_floor: bool = true


func _physics_process(delta: float) -> void:
	velocity.x = config.run_speed
	if not is_on_floor():
		velocity.y -= config.gravity * delta

	if Input.is_action_just_pressed("jump") and jumps_used < config.max_jumps:
		velocity.y = config.jump_impulse
		jumps_used += 1
		if not is_on_floor():
			air_jump_performed.emit()

	move_and_slide()

	if is_on_floor() and not _was_on_floor:
		jumps_used = 0
		landed.emit()
	_was_on_floor = is_on_floor()


# API de lectura estable para V2: solo datos, sin efectos.
func get_state() -> Dictionary:
	return {
		"jumps_used": jumps_used,
		"vertical_velocity": velocity.y,
		"on_floor": is_on_floor(),
	}
