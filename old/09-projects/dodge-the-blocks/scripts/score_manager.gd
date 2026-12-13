class_name ScoreManager
extends Node
## Survival time and near-miss bonuses. Knows nothing about the UI.

signal score_changed(score: int, gained: int)
signal milestone(value: int)

var score := 0
var elapsed := 0.0
var bonus := 0
var running := false

var _next_milestone := GameConfig.MILESTONE_STEP


func reset() -> void:
	score = 0
	elapsed = 0.0
	bonus = 0
	running = false
	_next_milestone = GameConfig.MILESTONE_STEP


func start() -> void:
	running = true


func stop() -> void:
	running = false


func add_bonus(points: int) -> void:
	if points <= 0:
		return
	bonus += points
	score += points
	score_changed.emit(score, points)
	_check_milestones()


func _process(delta: float) -> void:
	if not running:
		return
	elapsed += delta
	recompute()


## Recalculates from `elapsed` and `bonus`. Separate from _process so tests can
## drive the clock without waiting in real time.
func recompute() -> void:
	var target := GameConfig.score_for_time(elapsed) + bonus
	if target == score:
		return
	var gained := target - score
	score = target
	score_changed.emit(score, gained)
	_check_milestones()


func _check_milestones() -> void:
	while score >= _next_milestone:
		milestone.emit(_next_milestone)
		_next_milestone += GameConfig.MILESTONE_STEP
