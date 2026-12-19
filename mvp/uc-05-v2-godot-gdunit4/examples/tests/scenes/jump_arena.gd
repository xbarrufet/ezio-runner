# EJEMPLO ILUSTRATIVO (UC-05). Ruta en el juego: tests/scenes/jump_arena.gd
# BOCETO sin ejecutar. Reenvia las senales del jugador desde la raiz de la escena, porque
# `await_signal` del scene runner opera sobre la escena raiz (SIN VERIFICAR; alternativa:
# `await_func("is_grounded")` sobre un metodo de la raiz).
extends Node3D

signal landed
signal air_jump_performed

@onready var player: Node = $Player


func _ready() -> void:
	player.landed.connect(func(): landed.emit())
	player.air_jump_performed.connect(func(): air_jump_performed.emit())


# Lectura para el escenario: delega en el jugador real.
func get_state() -> Dictionary:
	return player.get_state()
