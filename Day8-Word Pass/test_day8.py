from day8 import main


def test_main_returns_seed_and_password():
    assert main() == {
        "seed": "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc",
        "password": "dceacbed",
    }
