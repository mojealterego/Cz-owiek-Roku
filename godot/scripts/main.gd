extends Node3D
## Executable greybox: title, opening cards, stage, inspectable objects, choices,
## photograph capture, touchscreen movement, persistent chapter progress.

const State = preload("res://scripts/narrative_state.gd")
const THEME_BG := Color(0.035, 0.035, 0.042, 0.94)
const IVORY := Color(0.94, 0.88, 0.76)
const GOLD := Color(0.83, 0.65, 0.31)
const BURGUNDY := Color(0.29, 0.045, 0.065)
const MOVE_SPEED := 3.4

const TEXT := {
	"pl": {
		"title": "THE BETTER NARATIVE",
		"campaign_title": "WYBIERZ PERSPEKTYWĘ",
		"campaign_note": "Dwie niezależne kampanie. Każda pokazuje wydarzenia z perspektywy innego bohatera.",
		"campaign_andrzej": "ANDRZEJ — CZŁOWIEK ROKU",
		"campaign_weronika": "WERONIKA — OCZAMI ALIENATORKI",
		"continue_andrzej": "KONTYNUUJ — ANDRZEJ",
		"continue_weronika": "KONTYNUUJ — WERONIKA",
		"prologue_weronika": "SŁOWO OD WERONIKI",
		"prologue_note_weronika": "Akt I — Próba generalna. Cieszyn, grudzień 2023. Weronika przychodzi do Teatru im. Adama Mickiewicza z Zuzią na galę, podczas której Andrzej odbiera wyróżnienie. To osobna perspektywa oparta na pierwszym rozdziale książki.",
		"movement_weronika": "Perspektywa Weroniki: foyer i widownia. Zbadaj szybę, miejsce Zuzi lub scenę.",
		"theater_glass": "W szybie foyer Weronika sprawdza wygląd przed wejściem na salę. Widownia staje się kolejną sceną społeczną.",
		"zuzi_seat": "Zuzia chce zająć miejsce, z którego będzie mogła pomachać tacie. Jej radość wyznacza inny punkt widzenia niż towarzyskie spojrzenia.",
		"stage_gala": "Na scenie trwa gala. Andrzej odbiera kolejne wyróżnienie, a Weronika obserwuje reakcje sali i własną rodzinę.",
		"act_weronika": "AKT I — PRÓBA GENERALNA",
		"act_quote_weronika": "Światła, spojrzenia i role. W tym teatrze nawet widownia gra.",
		"chapter_weronika": "ROZDZIAŁ 1 — PRÓBA GENERALNA",
		"chapter_quote_weronika": "Publiczność wierzy w role, nie w ludzi.",
		"chapter_note_weronika": "Grudzień 2023 • Cieszyn • Teatr im. Adama Mickiewicza",
		"enter_weronika": "WEJDŹ DO FOYER",
		"choose_header_weronika": "NA CZYM SKUPISZ UWAGĘ?",
		"choice_weronika_a": "OBSERWUJ SCENĘ I WIDOWNIĘ",
		"choice_weronika_b": "SKUP SIĘ NA ZUZI",
		"choice_result_weronika_a": "Weronika zapamiętuje gesty, światła i społeczną grę na widowni.",
		"choice_result_weronika_b": "Weronika skupia uwagę na Zuzi, która chce, by ojciec ją zauważył.",
		"checkpoint_weronika": "ZAPISANO. WER-CH01: PRÓBA GENERALNA",
		"prototype_end_weronika": "Koniec greyboxu WER-CH01. Rozdziały 02–70 oraz Akt Łaski (71–73) nie są jeszcze implementacją 3D.",
		"start": "ROZPOCZNIJ", "continue": "KONTYNUUJ ZAPIS", "resume": "KONTYNUUJ",
		"prologue": "SŁOWO OD CZŁOWIEKA ROKU",
		"prologue_note": "Prolog filmowy. Pełny odczyt autorskiego tekstu i nagranie lektora muszą zostać dołączone jako zatwierdzony, chroniony zasób. Ta wersja zawiera oryginalną inscenizację bez zastępczej imitacji nagrania.",
		"prologue_skip": "PRZEJDŹ DO AKTU I (BEZ NAGRANIA)",
		"act": "AKT I — PĘKNIĘCIE", "act_quote": "Każde pęknięcie zaczyna się od milczenia.",
		"chapter": "ROZDZIAŁ I", "chapter_quote": "„Piekło to inni.” — Jean-Paul Sartre",
		"chapter_note": "(Albo po prostu Cieszyn w grudniowy wieczór.) — Andrzej, Pamiętnik Sprawcy, Cieszyn 2023 r.",
		"enter": "WEJDŹ ZA KULISY", "inspect": "ZBADAJ", "photo": "ZDJĘCIE", "gallery": "GALERIA", "geodata": "MAPA 1:1 — PUNKTY KONTROLNE",
		"movement": "Ruch: WASD / przyciski dotykowe. Podejdź do aparatu, programu gali lub fotografii.",
		"camera": "Aparat fotograficzny — narzędzie obserwacji i przyszłych dowodów.",
		"gala": "Program gali — sceniczna fasada sukcesu i lista gości.",
		"family": "Fotografia rodzinna — pamięć, której nie widać w świetle reflektorów.",
		"choose_header": "CO ZROBISZ, ZANIM WYJDZIESZ NA SCENĘ?",
		"choice_a": "SFOTOGRAFUJ WIDOWNIĘ", "choice_b": "ODŁÓŻ APARAT I SŁUCHAJ",
		"choice_result_a": "Pozostaje kadr pierwszego rzędu. Dźwięki sali zagłusza migawka.",
		"choice_result_b": "Zapamiętujesz urywki rozmów i niespokojny szmer sali.",
		"checkpoint": "ZAPISANO. CH01: WRĘCZENIE WYRÓŻNIENIA",
		"prototype_end": "Koniec grywalnego fragmentu CH01. Rozdziały 02–70 nie są jeszcze implementacją 3D.",
		"restart": "POWRÓT DO MENU", "close": "ZAMKNIJ", "no_photos": "Brak zdjęć z tego przejścia.",
		"snapshot": "Fotografia zapisana w urządzeniu.", "snapshot_error": "Błąd zapisu fotografii.",
		"save_error": "Uwaga: zapis postępu nie powiódł się.",
		"previous_photo": "POPRZEDNIE", "next_photo": "NASTĘPNE", "photo_missing": "Nie można otworzyć tej fotografii.",
	},
	"en": {
		"title": "THE BETTER NARATIVE",
		"campaign_title": "CHOOSE A PERSPECTIVE",
		"campaign_note": "Two independent campaigns. Each presents events from a different protagonist's point of view.",
		"campaign_andrzej": "ANDRZEJ — MAN OF THE YEAR",
		"campaign_weronika": "WERONIKA — THROUGH THE ALIENATOR'S EYES",
		"continue_andrzej": "CONTINUE — ANDRZEJ",
		"continue_weronika": "CONTINUE — WERONIKA",
		"prologue_weronika": "A WORD FROM WERONIKA",
		"prologue_note_weronika": "Act I — The Dress Rehearsal. Cieszyn, December 2023. Weronika arrives at the Adam Mickiewicz Theatre with Zuzia for the gala where Andrzej receives an award. This is a separate perspective based on the book's first chapter.",
		"movement_weronika": "Weronika's perspective: foyer and auditorium. Inspect the glass, Zuzia's seat or the stage.",
		"theater_glass": "In the foyer glass, Weronika checks her appearance before entering the auditorium. The audience becomes another social stage.",
		"zuzi_seat": "Zuzia wants a seat from which she can wave to her dad. Her excitement creates a different point of view from the audience's social glances.",
		"stage_gala": "The gala is under way. Andrzej receives another award while Weronika watches the room and her family.",
		"act_weronika": "ACT I — THE DRESS REHEARSAL",
		"act_quote_weronika": "Lights, glances and roles. In this theatre, even the audience performs.",
		"chapter_weronika": "CHAPTER 1 — THE DRESS REHEARSAL",
		"chapter_quote_weronika": "The audience believes in roles, not people.",
		"chapter_note_weronika": "December 2023 • Cieszyn • Adam Mickiewicz Theatre",
		"enter_weronika": "ENTER THE FOYER",
		"choose_header_weronika": "WHAT WILL YOU FOCUS ON?",
		"choice_weronika_a": "WATCH THE STAGE AND AUDIENCE",
		"choice_weronika_b": "FOCUS ON ZUZIA",
		"choice_result_weronika_a": "Weronika remembers the gestures, lights and social performance in the auditorium.",
		"choice_result_weronika_b": "Weronika focuses on Zuzia, who wants her father to notice her.",
		"checkpoint_weronika": "SAVED. WER-CH01: THE DRESS REHEARSAL",
		"prototype_end_weronika": "End of the WER-CH01 greybox. Chapters 02–70 and Akt Łaski (71–73) are not yet implemented in 3D.",
		"start": "BEGIN", "continue": "CONTINUE SAVE", "resume": "CONTINUE",
		"prologue": "A WORD FROM THE MAN OF THE YEAR",
		"prologue_note": "Film prologue. The complete author-approved reading and narrator recording must be provided as an approved, protected asset. This build uses an original staged opening without fabricating a replacement recording.",
		"prologue_skip": "CONTINUE TO ACT I (NO RECORDING)",
		"act": "ACT I — THE FRACTURE", "act_quote": "Every fracture begins with silence.",
		"chapter": "CHAPTER I", "chapter_quote": "“Hell is other people.” — Jean-Paul Sartre",
		"chapter_note": "(Or simply Cieszyn on a December evening.) — Andrzej, The Perpetrator's Diary, Cieszyn 2023.",
		"enter": "STEP BEHIND THE CURTAIN", "inspect": "INSPECT", "photo": "TAKE PHOTO", "gallery": "GALLERY", "geodata": "1:1 MAP — REFERENCE POINTS",
		"movement": "Move: WASD / touch buttons. Approach the camera, gala program or photograph.",
		"camera": "Camera — a tool for observation and future evidence.",
		"gala": "Gala program — the public façade of success and a list of guests.",
		"family": "Family photograph — the memory lost beneath the spotlights.",
		"choose_header": "WHAT WILL YOU DO BEFORE TAKING THE STAGE?",
		"choice_a": "PHOTOGRAPH THE AUDIENCE", "choice_b": "LOWER THE CAMERA AND LISTEN",
		"choice_result_a": "The first row remains on film. The shutter drowns out the hall.",
		"choice_result_b": "You remember scraps of conversation and the uneasy murmur of the hall.",
		"checkpoint": "SAVED. CH01: THE AWARD CEREMONY",
		"prototype_end": "End of playable CH01 slice. Chapters 02–70 are not yet implemented in 3D.",
		"restart": "RETURN TO MENU", "close": "CLOSE", "no_photos": "No photographs captured in this run.",
		"snapshot": "Photograph stored on device.", "snapshot_error": "Failed to save photograph.",
		"save_error": "Warning: could not save progress.",
		"previous_photo": "PREVIOUS", "next_photo": "NEXT", "photo_missing": "Cannot open this photograph.",
	},
}

var state = State.new()
var phase: String = "TITLE"
var hero: Node3D
var view_camera: Camera3D
var interface: Control
var overlay: Control
var status_label: Label
var interact_button: Button
var photo_button: Button
var nearest: String = ""
var inspect_locations: Dictionary = {
	"CAMERA": Vector3(-3, 0, 0),
	"GALA_PROGRAM": Vector3(0, 0, -2.0),
	"FAMILY_PHOTO": Vector3(3, 0, 0),
}
var weronika_inspect_locations: Dictionary = {
	"THEATER_GLASS": Vector3(-3, 0, 0),
	"ZUZI_SEAT": Vector3(0, 0, 4.5),
	"STAGE_GALA": Vector3(3, 0, -2.0),
}
var pad: Dictionary = {"left": false, "right": false, "up": false, "down": false}
var shot_in_progress: bool = false
var shot_count: int = 0
var gallery_index: int = 0

func t(key: String) -> String:
	return str(TEXT[state.language].get(key, key))

func _ready() -> void:
	_build_environment()
	_build_interface()
	call_deferred("_show_menu")

func _make_material(color: Color, metallic: float = 0.0) -> StandardMaterial3D:
	var material := StandardMaterial3D.new()
	material.albedo_color = color
	material.metallic = metallic
	material.roughness = 0.77
	return material

func _box(at: Vector3, dims: Vector3, color: Color, metal: float = 0.0) -> MeshInstance3D:
	var mesh := BoxMesh.new()
	mesh.size = dims
	mesh.material = _make_material(color, metal)
	var obj := MeshInstance3D.new()
	obj.mesh = mesh
	obj.position = at
	add_child(obj)
	return obj

func _build_environment() -> void:
	_box(Vector3(0, -0.15, 0), Vector3(23, 0.3, 17), Color(0.15, 0.13, 0.12))
	_box(Vector3(0, 2.5, -7.4), Vector3(23, 5, 0.4), Color(0.10, 0.09, 0.10))
	_box(Vector3(-11, 2, 0), Vector3(0.35, 4, 17), Color(0.16, 0.13, 0.14))
	_box(Vector3(11, 2, 0), Vector3(0.35, 4, 17), Color(0.16, 0.13, 0.14))
	_box(Vector3(0, 0.25, -5.5), Vector3(11, 0.5, 3), Color(0.22, 0.16, 0.11))
	_box(Vector3(-5.4, 2.8, -5.55), Vector3(0.6, 5.6, 0.45), GOLD)
	_box(Vector3(5.4, 2.8, -5.55), Vector3(0.6, 5.6, 0.45), GOLD)
	_box(Vector3(-2.85, 2.3, -5.7), Vector3(5.5, 4.6, 0.25), BURGUNDY)
	_box(Vector3(2.85, 2.3, -5.7), Vector3(5.5, 4.6, 0.25), BURGUNDY)
	_box(Vector3(0, 5.5, -5.7), Vector3(11, 0.4, 0.55), GOLD)
	for i in range(9):
		var x: float = -8.0 + float(i) * 2.0
		_box(Vector3(x, 0.42, 5), Vector3(1.35, 0.8, 1.15), Color(0.075, 0.068, 0.075))
		_box(Vector3(x, 0.55, 6.6), Vector3(1.35, 1.1, 0.25), Color(0.11, 0.085, 0.095))
	var prop_colors: Array[Color] = [Color(0.22, 0.24, 0.28), GOLD, Color(0.37, 0.32, 0.26)]
	var subjects: Array[String] = ["CAMERA", "GALA_PROGRAM", "FAMILY_PHOTO"]
	for i in range(3):
		_box(inspect_locations[subjects[i]] + Vector3(0, 0.55, 0), Vector3(0.8, 1.1, 0.55), prop_colors[i])
		_box(inspect_locations[subjects[i]] + Vector3(0, 1.16, 0), Vector3(0.55, 0.07, 0.52), IVORY)
	# Greybox props for Weronika's foyer and first-row perspective.
	_box(Vector3(-3, 1.25, 0), Vector3(1.15, 2.5, 0.08), Color(0.27, 0.34, 0.38, 0.62), 0.25)
	_box(Vector3(0, 0.55, 4.5), Vector3(0.48, 1.0, 0.42), Color(0.72, 0.34, 0.38))
	_box(Vector3(3, 0.9, -2.0), Vector3(0.65, 1.8, 0.4), GOLD)
	hero = Node3D.new()
	add_child(hero)
	hero.position = Vector3(0, 0, 3.0)
	var body := CapsuleMesh.new()
	body.radius = 0.3
	body.height = 1.75
	body.material = _make_material(Color(0.065, 0.14, 0.27))
	var figure := MeshInstance3D.new()
	figure.mesh = body
	figure.position = Vector3(0, 1.0, 0)
	hero.add_child(figure)
	view_camera = Camera3D.new()
	add_child(view_camera)
	view_camera.current = true
	view_camera.fov = 67
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-56, 19, 0)
	sun.light_energy = 0.7
	add_child(sun)
	var light := OmniLight3D.new()
	light.position = Vector3(0, 4.8, -4.5)
	light.light_color = Color(1, 0.78, 0.48)
	light.light_energy = 1.5
	light.omni_range = 16
	add_child(light)
	var env := WorldEnvironment.new()
	var environment := Environment.new()
	environment.background_mode = Environment.BG_COLOR
	environment.background_color = Color(0.055, 0.05, 0.06)
	environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	environment.ambient_light_color = Color(0.43, 0.35, 0.29)
	environment.ambient_light_energy = 0.9
	env.environment = environment
	add_child(env)
	_sync_camera()

func _sync_camera() -> void:
	if view_camera == null:
		return
	view_camera.global_position = hero.global_position + Vector3(2.8, 3.0, 6.6)
	view_camera.look_at(hero.global_position + Vector3(0, 1.25, -0.25))

func _label(message: String, size: int = 25, gold: bool = false) -> Label:
	var label := Label.new()
	label.text = message
	label.add_theme_color_override("font_color", GOLD if gold else IVORY)
	label.add_theme_font_size_override("font_size", size)
	label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	return label

func _button(message: String, into: Node, action: Callable) -> Button:
	var btn := Button.new()
	btn.text = message
	btn.custom_minimum_size = Vector2(240, 54)
	btn.add_theme_font_size_override("font_size", 20)
	btn.pressed.connect(action)
	into.add_child(btn)
	return btn

func _build_interface() -> void:
	if overlay != null and is_instance_valid(overlay):
		return
	var layer := CanvasLayer.new()
	add_child(layer)
	interface = Control.new()
	interface.set_anchors_preset(Control.PRESET_FULL_RECT)
	layer.add_child(interface)
	overlay = Control.new()
	overlay.set_anchors_preset(Control.PRESET_FULL_RECT)
	interface.add_child(overlay)

func _clear_overlay() -> void:
	if overlay == null or not is_instance_valid(overlay):
		_build_interface()
	for child in overlay.get_children():
		child.queue_free()
	status_label = null
	interact_button = null
	photo_button = null

func _modal(title: String, body: String) -> VBoxContainer:
	_clear_overlay()
	var shade := ColorRect.new()
	shade.color = THEME_BG
	shade.set_anchors_preset(Control.PRESET_FULL_RECT)
	overlay.add_child(shade)
	var margins := MarginContainer.new()
	margins.set_anchors_preset(Control.PRESET_FULL_RECT)
	margins.add_theme_constant_override("margin_left", 90)
	margins.add_theme_constant_override("margin_right", 90)
	margins.add_theme_constant_override("margin_top", 40)
	margins.add_theme_constant_override("margin_bottom", 40)
	overlay.add_child(margins)
	var content := VBoxContainer.new()
	content.alignment = BoxContainer.ALIGNMENT_CENTER
	content.add_theme_constant_override("separation", 22)
	margins.add_child(content)
	content.add_child(_label(title, 37, true))
	var sub := _label(body, 21)
	sub.custom_minimum_size.y = 100
	content.add_child(sub)
	return content

func _show_menu() -> void:
	phase = "TITLE"
	var container := _modal(t("title"), "ANDROID • MULTILINGUAL • CINEMATIC INTERACTIVE DRAMA")
	_button(t("start"), container, _new_game)
	if State.has_save("andrzej"):
		_button(t("continue_andrzej"), container, func() -> void: _continue_game("andrzej"))
	if State.has_save("weronika"):
		_button(t("continue_weronika"), container, func() -> void: _continue_game("weronika"))
	_button("POLSKI / ENGLISH", container, _toggle_language)
	_button(t("gallery"), container, _show_gallery)
	_button(t("geodata"), container, _open_world_reference)

func _show_campaign_select() -> void:
	phase = "CAMPAIGN_SELECT"
	var panel := _modal(t("campaign_title"), t("campaign_note"))
	_button(t("campaign_andrzej"), panel, func() -> void: _select_campaign("andrzej"))
	_button(t("campaign_weronika"), panel, func() -> void: _select_campaign("weronika"))
	_button(t("restart"), panel, _show_menu)

func _select_campaign(campaign_id: String) -> void:
	var lang: String = state.language
	state = State.new()
	state.language = lang
	if not state.set_campaign(campaign_id):
		_show_campaign_select()
		return
	hero.position = Vector3(0, 0, 3.0) if campaign_id == "andrzej" else Vector3(0, 0, 4.5)
	var figure := hero.get_child(0) as MeshInstance3D
	if figure != null and figure.mesh is CapsuleMesh:
		var actor_mesh := figure.mesh as CapsuleMesh
		actor_mesh.material = _make_material(Color(0.065, 0.14, 0.27) if campaign_id == "andrzej" else Color(0.52, 0.16, 0.28))
	_show_prologue()

func _toggle_language() -> void:
	state.language = "en" if state.language == "pl" else "pl"
	_show_menu()

func _new_game() -> void:
	_show_campaign_select()

func _continue_game(campaign_id: String = "andrzej") -> void:
	var loaded = State.read_save(campaign_id)
	if loaded == null:
		_show_menu()
		return
	state = loaded
	if state.chapter_completed:
		_show_end()
	else:
		_enter_world()

func _show_prologue() -> void:
	phase = "PROLOGUE"
	var title_key: String = "prologue_weronika" if state.campaign == "weronika" else "prologue"
	var note_key: String = "prologue_note_weronika" if state.campaign == "weronika" else "prologue_note"
	var panel := _modal(t(title_key), t(note_key))
	_button(t("prologue_skip"), panel, _show_curtain)

func _show_curtain() -> void:
	phase = "ACT"
	var act_title_key: String = "act_weronika" if state.campaign == "weronika" else "act"
	var act_quote_key: String = "act_quote_weronika" if state.campaign == "weronika" else "act_quote"
	var content := _modal(t(act_title_key), t(act_quote_key))
	_button(t("resume"), content, _open_curtain)

func _open_curtain() -> void:
	phase = "CURTAIN"
	_clear_overlay()
	var dims: Vector2 = get_viewport().get_visible_rect().size
	var left := ColorRect.new()
	left.color = BURGUNDY
	left.position = Vector2.ZERO
	left.size = Vector2(dims.x / 2.0 + 2.0, dims.y)
	overlay.add_child(left)
	var right := ColorRect.new()
	right.color = BURGUNDY
	right.position = Vector2(dims.x / 2.0, 0)
	right.size = Vector2(dims.x / 2.0 + 2.0, dims.y)
	overlay.add_child(right)
	var tween := create_tween()
	tween.set_parallel(true)
	tween.tween_property(left, "position:x", -dims.x / 2.0 - 4.0, 1.35)
	tween.tween_property(right, "position:x", dims.x + 4.0, 1.35)
	await tween.finished
	_show_chapter_card()

func _show_chapter_card() -> void:
	phase = "CHAPTER_CARD"
	var chapter_title_key: String = "chapter_weronika" if state.campaign == "weronika" else "chapter"
	var chapter_quote_key: String = "chapter_quote_weronika" if state.campaign == "weronika" else "chapter_quote"
	var chapter_note_key: String = "chapter_note_weronika" if state.campaign == "weronika" else "chapter_note"
	var enter_key: String = "enter_weronika" if state.campaign == "weronika" else "enter"
	var panel := _modal(t(chapter_title_key), t(chapter_quote_key) + "\n" + t(chapter_note_key))
	_button(t(enter_key), panel, _enter_world)

func _active_inspect_locations() -> Dictionary:
	return weronika_inspect_locations if state.campaign == "weronika" else inspect_locations

func _enter_world() -> void:
	if overlay == null or not is_instance_valid(overlay):
		_build_interface()
	phase = "EXPLORATION"
	_clear_overlay()
	var movement_key: String = "movement_weronika" if state.campaign == "weronika" else "movement"
	status_label = _label(t(movement_key), 18)
	status_label.anchor_right = 1.0
	status_label.offset_top = 10
	status_label.offset_bottom = 68
	overlay.add_child(status_label)
	var top := HBoxContainer.new()
	top.position = Vector2(18, 70)
	overlay.add_child(top)
	_button(t("gallery"), top, _show_gallery)
	var bottom := HBoxContainer.new()
	bottom.set_anchors_preset(Control.PRESET_BOTTOM_WIDE)
	bottom.offset_left = 16
	bottom.offset_right = -16
	bottom.offset_top = -90
	bottom.offset_bottom = -12
	bottom.alignment = BoxContainer.ALIGNMENT_END
	overlay.add_child(bottom)
	for binding in [["◀","left"],["▲","up"],["▼","down"],["▶","right"]]:
		var btn := _button(binding[0], bottom, func() -> void: pass)
		btn.custom_minimum_size = Vector2(75, 65)
		btn.button_down.connect(func() -> void: pad[binding[1]] = true)
		btn.button_up.connect(func() -> void: pad[binding[1]] = false)
	photo_button = _button(t("photo"), bottom, _take_photo)
	photo_button.custom_minimum_size = Vector2(148, 65)
	interact_button = _button(t("inspect"), bottom, _inspect_nearest)
	interact_button.custom_minimum_size = Vector2(140, 65)
	interact_button.visible = false
	_sync_camera()

func _physics_process(delta: float) -> void:
	if phase != "EXPLORATION":
		return
	var axis := Vector2(
		float(Input.is_key_pressed(KEY_D)) - float(Input.is_key_pressed(KEY_A)) + float(pad["right"]) - float(pad["left"]),
		float(Input.is_key_pressed(KEY_S)) - float(Input.is_key_pressed(KEY_W)) + float(pad["down"]) - float(pad["up"])
	).normalized()
	hero.position.x = clampf(hero.position.x + axis.x * MOVE_SPEED * delta, -8.0, 8.0)
	hero.position.z = clampf(hero.position.z + axis.y * MOVE_SPEED * delta, -4.4, 6.4)
	_sync_camera()
	nearest = ""
	var nearest_distance: float = 2.1
	for key in _active_inspect_locations():
		var distance: float = hero.position.distance_to(_active_inspect_locations()[key])
		if distance < nearest_distance:
			nearest_distance = distance
			nearest = key
	if interact_button != null:
		interact_button.visible = nearest != "" and nearest not in state.inspected

func _inspect_nearest() -> void:
	if phase != "EXPLORATION" or nearest == "":
		return
	if not state.mark_inspected(nearest):
		return
	if not state.write_save():
		push_warning(t("save_error"))
	var descriptions := {
		"CAMERA": "camera",
		"GALA_PROGRAM": "gala",
		"FAMILY_PHOTO": "family",
		"THEATER_GLASS": "theater_glass",
		"ZUZI_SEAT": "zuzi_seat",
		"STAGE_GALA": "stage_gala",
	}
	phase = "INSPECTED"
	var panel := _modal(t("inspect"), t(descriptions[nearest]))
	if state.inspected.size() >= 2:
		_button(t("resume"), panel, _show_choice)
	else:
		_button(t("resume"), panel, _enter_world)

func _show_choice() -> void:
	phase = "CHOICE"
	if state.campaign == "weronika":
		var panel := _modal(t("choose_header_weronika"), t("chapter_weronika"))
		_button(t("choice_weronika_a"), panel, func() -> void: _commit_choice("OBSERVE_STAGE"))
		_button(t("choice_weronika_b"), panel, func() -> void: _commit_choice("FOCUS_ON_ZUZIA"))
	else:
		var panel := _modal(t("choose_header"), t("chapter"))
		_button(t("choice_a"), panel, func() -> void: _commit_choice("PHOTO_AUDIENCE"))
		_button(t("choice_b"), panel, func() -> void: _commit_choice("LISTEN_AUDIENCE"))

func _commit_choice(value: String) -> void:
	if not state.choose(value) or not state.complete():
		return
	if not state.write_save():
		push_warning(t("save_error"))
	_show_end()

func _show_end() -> void:
	phase = "CH01_COMPLETED"
	var response_key: String = ""
	var title_key: String = "checkpoint"
	var ending_key: String = "prototype_end"
	if state.campaign == "weronika":
		response_key = "choice_result_weronika_a" if state.choice == "OBSERVE_STAGE" else "choice_result_weronika_b"
		title_key = "checkpoint_weronika"
		ending_key = "prototype_end_weronika"
	else:
		response_key = "choice_result_a" if state.choice == "PHOTO_AUDIENCE" else "choice_result_b"
	var panel := _modal(t(title_key), t(response_key) + "\n\n" + t(ending_key))
	_button(t("gallery"), panel, _show_gallery)
	_button(t("restart"), panel, _show_menu)

func _take_photo() -> void:
	if phase != "EXPLORATION" or shot_in_progress or state.shots.size() >= State.MAX_SHOTS:
		return
	shot_in_progress = true
	await RenderingServer.frame_post_draw
	var picture: Image = get_viewport().get_texture().get_image()
	shot_count += 1
	var path: String = "user://photos/shot_%s_%s.png" % [str(Time.get_unix_time_from_system()), str(shot_count)]
	var directory: String = ProjectSettings.globalize_path("user://photos")
	DirAccess.make_dir_recursive_absolute(directory)
	var error: Error = picture.save_png(path)
	if error == OK and state.add_shot(path):
		if state.write_save():
			if status_label != null:
				status_label.text = t("snapshot")
		else:
			state.shots.erase(path)
			DirAccess.remove_absolute(ProjectSettings.globalize_path(path))
			push_warning(t("save_error"))
			if status_label != null:
				status_label.text = t("snapshot_error")
	else:
		if error == OK:
			DirAccess.remove_absolute(ProjectSettings.globalize_path(path))
		if status_label != null:
			status_label.text = t("snapshot_error")
	shot_in_progress = false

func _show_gallery() -> void:
	var previous: String = phase
	gallery_index = maxi(0, state.shots.size() - 1)
	_render_gallery(previous)

func _render_gallery(return_phase: String) -> void:
	phase = "GALLERY"
	var count: int = state.shots.size()
	var caption: String = t("no_photos") if count == 0 else "%s %d / %d" % [t("photo"), gallery_index + 1, count]
	var panel := _modal(t("gallery"), caption)
	if count > 0:
		var image_path: String = state.shots[gallery_index]
		var png := Image.new()
		if State._valid_photo_path(image_path) and FileAccess.file_exists(image_path) and png.load(image_path) == OK:
			var picture := TextureRect.new()
			picture.texture = ImageTexture.create_from_image(png)
			picture.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			picture.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
			picture.custom_minimum_size = Vector2(320, 190)
			panel.add_child(picture)
		else:
			panel.add_child(_label(t("photo_missing"), 18))
		if gallery_index > 0:
			_button(t("previous_photo"), panel, func() -> void:
				gallery_index -= 1
				_render_gallery(return_phase)
			)
		if gallery_index + 1 < count:
			_button(t("next_photo"), panel, func() -> void:
				gallery_index += 1
				_render_gallery(return_phase)
			)
	_button(t("close"), panel, func() -> void:
		if return_phase == "EXPLORATION":
			_enter_world()
		elif return_phase == "CH01_COMPLETED":
			_show_end()
		else:
			_show_menu()
	)

func _open_world_reference() -> void:
	get_tree().change_scene_to_file("res://scenes/world_preview.tscn")
