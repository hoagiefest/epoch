from astronomy.service import EPHEMERIS_DIR, ephemeris

def test_the_ephemeris_folder_does_not_depend_on_where_you_run_from():
    assert EPHEMERIS_DIR.is_absolute()
    assert EPHEMERIS_DIR.parts[-2:] == ("data", "ephemeris")

def test_the_ephemeris_is_loaded_once():
    assert ephemeris() is ephemeris()