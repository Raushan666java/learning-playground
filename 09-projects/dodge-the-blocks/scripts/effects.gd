class_name Effects
extends Node2D
## A fixed pool of particle emitters, recycled by index.
##
## Particles are the one place where creating nodes per event is tempting; this
## pool means a shield block or a crash costs nothing after startup.

const POOL_SIZE := 6

var _pool: Array[CPUParticles2D] = []
var _next := 0


func _ready() -> void:
	for i in POOL_SIZE:
		var particles := CPUParticles2D.new()
		particles.emitting = false
		particles.one_shot = true
		particles.amount = 20
		particles.lifetime = 0.55
		particles.explosiveness = 0.95
		particles.direction = Vector2(0.0, -1.0)
		particles.spread = 180.0
		particles.initial_velocity_min = 110.0
		particles.initial_velocity_max = 330.0
		particles.scale_amount_min = 2.0
		particles.scale_amount_max = 5.0
		particles.damping_min = 80.0
		particles.damping_max = 150.0
		particles.gravity = Vector2(0.0, 420.0)
		add_child(particles)
		_pool.append(particles)


func burst(at: Vector2, color: Color) -> void:
	if _pool.is_empty():
		return
	var particles := _pool[_next]
	_next = (_next + 1) % _pool.size()
	particles.position = at
	particles.color = color
	particles.restart()
	particles.emitting = true
