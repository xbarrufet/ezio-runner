# EJEMPLO ILUSTRATIVO (UC-09): BOCETO sin ejecutar. Ruta en el juego: game/scripts/view/player_view.gd
# La vista conoce al mundo y se suscribe a su señal; el mundo no conoce la vista.
extends Node3D

@export var world_path: NodePath
@onready var _flash: Node3D = $AirJumpFlash   # destello placeholder

func _ready() -> void:
	var world := get_node(world_path)
	world.air_jump_performed.connect(_on_air_jump_performed)

func _on_air_jump_performed() -> void:
	_flash.visible = true
	await get_tree().create_timer(0.15).timeout
	_flash.visible = false
