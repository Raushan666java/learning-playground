extends Node
## Autoload: Audio
##
## Owns the Music and SFX buses, one music player and a small round-robin pool
## of SFX players. Assets are loaded lazily and tolerantly: a missing .wav logs a
## warning instead of crashing the game.

const MUSIC_PATH := "res://assets/audio/music_loop.wav"
const SFX_PATHS := {
	"click": "res://assets/audio/sfx_click.wav",
	"point": "res://assets/audio/sfx_point.wav",
	"hit": "res://assets/audio/sfx_hit.wav",
	"shield": "res://assets/audio/sfx_shield.wav",
	"start": "res://assets/audio/sfx_start.wav",
	"gameover": "res://assets/audio/sfx_gameover.wav",
	"milestone": "res://assets/audio/sfx_milestone.wav",
}
const SFX_VOICES := 6

var music_volume := 0.7
var sfx_volume := 0.8

var _music_player: AudioStreamPlayer
var _sfx_players: Array[AudioStreamPlayer] = []
var _sfx_cache: Dictionary = {}
var _next_voice := 0
var _wanted_music := ""
var _paused_for_focus := false
## Headless runs have no output device. Playing there only burns CPU and makes
## the audio backend hold playbacks until shutdown, so playback is disabled.
var _audio_enabled := true


func _ready() -> void:
	# Audio is driven manually around pause and focus loss, so it must keep
	# processing while the scene tree is paused.
	process_mode = Node.PROCESS_MODE_ALWAYS
	_audio_enabled = DisplayServer.get_name() != "headless"
	_ensure_bus("Music")
	_ensure_bus("SFX")

	_music_player = AudioStreamPlayer.new()
	_music_player.name = "MusicPlayer"
	_music_player.bus = "Music"
	add_child(_music_player)

	for i in SFX_VOICES:
		var player := AudioStreamPlayer.new()
		player.name = "Sfx%d" % i
		player.bus = "SFX"
		add_child(player)
		_sfx_players.append(player)


func _ensure_bus(bus_name: String) -> int:
	var index := AudioServer.get_bus_index(bus_name)
	if index != -1:
		return index
	AudioServer.add_bus()
	index = AudioServer.bus_count - 1
	AudioServer.set_bus_name(index, bus_name)
	AudioServer.set_bus_send(index, "Master")
	return index


# ---------------------------------------------------------------- volume

func set_music_volume(value: float) -> void:
	music_volume = clampf(value, 0.0, 1.0)
	_apply_bus_volume("Music", music_volume)


func set_sfx_volume(value: float) -> void:
	sfx_volume = clampf(value, 0.0, 1.0)
	_apply_bus_volume("SFX", sfx_volume)


func _apply_bus_volume(bus_name: String, value: float) -> void:
	var index := _ensure_bus(bus_name)
	AudioServer.set_bus_mute(index, value <= 0.001)
	AudioServer.set_bus_volume_db(index, linear_to_db(maxf(value, 0.001)))


# ---------------------------------------------------------------- music

func play_music(path: String = MUSIC_PATH) -> void:
	if not _audio_enabled:
		return
	if path == _wanted_music and _music_player.playing:
		return
	var stream := _load_stream(path, true)
	if stream == null:
		return
	_wanted_music = path
	_music_player.stream = stream
	_music_player.play()


func stop_music() -> void:
	_wanted_music = ""
	_music_player.stop()


func pause_music(paused: bool) -> void:
	_music_player.stream_paused = paused


func is_music_playing() -> bool:
	return _music_player != null and _music_player.playing


# ---------------------------------------------------------------- sfx

func play_sfx(name: String) -> void:
	if not _audio_enabled:
		return
	if sfx_volume <= 0.001:
		return
	var stream: AudioStream = _sfx_cache.get(name, null)
	if stream == null:
		var path: String = SFX_PATHS.get(name, "")
		if path.is_empty():
			return
		stream = _load_stream(path)
		if stream == null:
			return
		_sfx_cache[name] = stream
	if _sfx_players.is_empty():
		return
	var player := _sfx_players[_next_voice]
	_next_voice = (_next_voice + 1) % _sfx_players.size()
	player.stream = stream
	player.play()


## Loads a stream, optionally sets WAV files to loop and caches nothing here.
## Returns null on a missing or broken file so callers never have to care.
func _load_stream(path: String, loop: bool = false) -> AudioStream:
	if not ResourceLoader.exists(path):
		push_warning("Audio asset missing: %s" % path)
		return null
	var loaded := load(path)
	if loaded == null or not (loaded is AudioStream):
		push_warning("Audio asset is not a stream: %s" % path)
		return null
	var stream := (loaded as AudioStream).duplicate() as AudioStream
	if loop and stream is AudioStreamWAV:
		var wav := stream as AudioStreamWAV
		wav.loop_mode = AudioStreamWAV.LOOP_FORWARD
		wav.loop_begin = 0
		wav.loop_end = int(wav.get_length() * float(wav.mix_rate))
	return stream


# ---------------------------------------------------------------- lifecycle

func _notification(what: int) -> void:
	match what:
		NOTIFICATION_APPLICATION_PAUSED, NOTIFICATION_WM_WINDOW_FOCUS_OUT:
			if _music_player != null and _music_player.playing:
				_music_player.stream_paused = true
				_paused_for_focus = true
		NOTIFICATION_APPLICATION_RESUMED, NOTIFICATION_WM_WINDOW_FOCUS_IN:
			if _paused_for_focus and _music_player != null:
				_music_player.stream_paused = false
				_paused_for_focus = false


func vibrate(duration_ms: int = 30) -> void:
	if not Settings.vibrate:
		return
	Input.vibrate_handheld(duration_ms)


func _exit_tree() -> void:
	stop_all()


## Stops and detaches every stream. Called before shutdown and by tests so an
## actively playing duplicated WAV cannot survive as an ObjectDB leak.
func stop_all() -> void:
	if _music_player != null:
		_music_player.stop()
		_music_player.stream = null
	for player in _sfx_players:
		player.stop()
		player.stream = null
	_sfx_cache.clear()
	_wanted_music = ""
	_paused_for_focus = false
