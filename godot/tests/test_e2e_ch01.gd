extends SceneTree
## Dual-campaign interactive contract. Runs headless; does not prove physical touch acceptance.
const State = preload("res://scripts/narrative_state.gd")
var fails: int = 0

func _initialize() -> void:
	call_deferred("_run")

func _check(ok: bool, context: String) -> void:
	if ok:
		print("PASS: " + context)
	else:
		fails += 1
		push_error("FAIL: " + context)

func _clear_campaign_saves() -> void:
	for campaign_id in State.CAMPAIGNS:
		var save_path: String = State.save_path_for_campaign(campaign_id)
		DirAccess.remove_absolute(ProjectSettings.globalize_path(save_path))
	DirAccess.remove_absolute(ProjectSettings.globalize_path("user://moty.save.json"))

func _run() -> void:
	_clear_campaign_saves()
	for campaign_id in ["andrzej", "weronika"]:
		for locale in ["pl", "en"]:
			var game = load("res://scenes/main.tscn").instantiate()
			root.add_child(game)
			await process_frame
			await process_frame
			_check(game.phase == "TITLE", "Main menu loads " + campaign_id + " / " + locale)
			game.state.language = locale
			game._new_game()
			_check(game.phase == "CAMPAIGN_SELECT", "Campaign selector opens " + campaign_id + " / " + locale)
			game._select_campaign(campaign_id)
			_check(game.phase == "PROLOGUE" and game.state.campaign == campaign_id,
				"Correct campaign enters prologue " + campaign_id + " / " + locale)
			game._show_curtain()
			_check(game.phase == "ACT", "Act title " + campaign_id + " / " + locale)
			game._show_chapter_card()
			_check(game.phase == "CHAPTER_CARD", "Chapter card " + campaign_id + " / " + locale)
			game._enter_world()
			_check(game.phase == "EXPLORATION", "Playable opening scene " + campaign_id + " / " + locale)
			var first_inspection: String = "CAMERA" if campaign_id == "andrzej" else "THEATER_GLASS"
			var second_inspection: String = "FAMILY_PHOTO" if campaign_id == "andrzej" else "ZUZI_SEAT"
			_check(game.state.mark_inspected(first_inspection), "First campaign-specific inspection " + campaign_id)
			_check(game.state.mark_inspected(second_inspection), "Second campaign-specific inspection " + campaign_id)
			game._show_choice()
			_check(game.phase == "CHOICE", "Shows a campaign-specific choice " + campaign_id + " / " + locale)
			var option: String = ""
			if campaign_id == "andrzej":
				option = "PHOTO_AUDIENCE" if locale == "pl" else "LISTEN_AUDIENCE"
			else:
				option = "OBSERVE_STAGE" if locale == "pl" else "FOCUS_ON_ZUZIA"
			game._commit_choice(option)
			_check(game.phase == "CH01_COMPLETED", "Chapter checkpoint " + campaign_id + " / " + locale)
			_check(game.state.chapter_completed, "Chapter completion stored " + campaign_id + " / " + locale)
			_check(game.state.choice == option, "Correct campaign-specific decision " + campaign_id + " / " + locale)
			var saved = State.read_save(campaign_id)
			_check(saved != null and saved.language == locale and saved.choice == option and saved.campaign == campaign_id,
				"Independent campaign save/load " + campaign_id + " / " + locale)
			game._show_menu()
			_check(game.phase == "TITLE", "Menu recovers after chapter " + campaign_id + " / " + locale)
			game._continue_game(campaign_id)
			_check(game.phase == "CH01_COMPLETED", "Continue reopens the matching campaign " + campaign_id + " / " + locale)
			game.queue_free()
			await process_frame
	var weronika_path: String = State.save_path_for_campaign("weronika")
	var f := FileAccess.open(weronika_path, FileAccess.WRITE)
	f.store_string("{\"schema\":999,\"campaign\":\"weronika\",\"chapter\":70}")
	f.close()
	_check(State.read_save("weronika") == null, "Reject corrupt or forged Weronika save")
	_check(State.read_save("andrzej") != null, "Andrzej save remains independent after Weronika corruption")
	_clear_campaign_saves()
	print("DUAL CAMPAIGN INTERACTIVE E2E FAILURES: ", fails)
	quit(0 if fails == 0 else 1)
