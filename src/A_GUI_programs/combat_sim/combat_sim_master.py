"""
the goal of this file is to:
1. ✅ calculate initiative and use a step system
   ✅ to tell you who's initiative it is
2. ✅ take in damage against monsters and tell if they're dead or not. hp stored as a variable
3. ✅ take in healing against monsters and tell they're new hp value. hp stored as a variable
4. ✅ have monster dictionaries stored in a list.
5. ✅ smooth GUi interface. interaction instructions top,
   get_damage_and_chance_to_hit.py stuff middle, verbose bullshit below that.
6. ✅ monsters can attack with accurate attack information
7. ✅ utility abilities are showcased
8. ❌ GUI shows how many actions / multiattacks a monster has left in the attack GUI
    a. so if you have a monster attack, and they can attack twice the gui would say
    something like 1/2 actions used or something.
9. ✅ monster list selections screen
    a. like you are asked which encounter you want to run.
    b. this means you have to have manually loaded monsters
    c. and those monsters have to have acceptable spreadsheet values.
10. ✅ make action "markdown to dictionary" parser.
    a. i'll read a stat block, put that information into a markdown file
    b. i'll put that markdown file through the markdown parser,
     and it will create a list of dictionaries that will store the attack information
    c. that information will be stored in teh spreadsheet cells.
        i. is that a good idea though?
        ii. counter question, it's not lik putting each action in their separate cell is a better idea.
11. ❌ design and implement legendary actions
13. ✅ fix bug where if i have multiple monsters of the same type and try to add or take away health it counts for all mosnters of that type.
14. ❌ design and implement import and export system that stores monster list of dicts in files in a directory.
"""
import sys
import time
from pathlib import Path

from A_GUI_programs.combat_sim.combat_sim_cycle_combat import combat_sim_cycle_combat
from A_GUI_programs.combat_sim.combat_sim_get_monster_list_thru_menu import combat_sim_get_monster_list_thru_menu
from A_GUI_programs.combat_sim.combat_sim_initative import take_initiative_roles
from A_GUI_programs.combat_sim.monster_list_of_dicts_folder.default_monster_list import get_monster_list
from A_GUI_programs.universal_terminal_clear import universal_terminal_clear
from universal_functions.spreadsheet_stuff.dict_based_database_interpretors.get_dict_from_csv_file import \
    get_dict_from_csv_file


def ask_to_run_combat_sim_master():
    print("You've ran \"combat_sim_master.py\" . Would you like to continue? (y/n)")
    user_info = input()

    while True:
        if user_info == "y":
            print("running program...")
            time.sleep(0.5)
            return None

        elif user_info == "n":
            print("exiting program.")
            exit(0)

        elif user_info == "skip_i" or user_info == "FUCK_YOU":
            print("you're skipping the initiative setting with default values.")
            time.sleep(0.5)
            universal_terminal_clear()
            return "skip_i"

        else:
            universal_terminal_clear()
            print("You've ran \"combat_sim_master.py\" . Would you like to continue? (y/n)")
            user_info = input("Invalid input. Must be 'y' or 'n'\n")

    #TODO: add a quit here
    print("ERROR: ask_to_run_combat_sim_master: broke out of while user_info loop. shidding pants and returning None.")
    return None

def combat_sim_master():
    tab_amount = "\t"
    show_prints = True

    universal_terminal_clear()
    possible_skip_code = ask_to_run_combat_sim_master()

    #these are default values, they get pasted over by "take_initiative_roles()"
    initiative_rolls_dictionary = \
    {
        "Mikey": 1,
        "Forest": 2,
        "Thalis": 3,
        "Micheal": 4,
        "Evil": 5,  # these are the monsters, AKA the bad guys.
        "Good": None  # these are DM controlled allies. They're not always there so this can be Null.
    }

    # fetching the large ahh dictionary
    """
    combat_sim_cycle_combat_path_to_monsters_csv_file = \
        "../../../sheets/monsters_all_stats_homebrew/monsters_all_stats_homebrew.csv"
    """

    # Locate the monster database.
    # When running as a PyInstaller EXE, the database folder sits beside the EXE.
    # When running from source, the database stays in the repository's sheets folder.
    if getattr(sys, "frozen", False):
        application_directory = Path(sys.executable).resolve().parent
        database_directory = application_directory / "monsters_all_stats_homebrew"
    else:
        project_root = Path(__file__).resolve().parents[3]
        database_directory = (
            project_root
            / "sheets"
            / "monsters_all_stats_homebrew"
        )

    # Prefer CSV, but use TSV if the CSV is unavailable.
    database_candidates = [
        database_directory / "monsters_all_stats_homebrew.csv",
        database_directory / "monsters_all_stats_homebrew.tsv",
    ]
    combat_sim_cycle_combat_path_to_monsters_csv_file = next(
        (path for path in database_candidates if path.is_file()),
        None
    )

    if combat_sim_cycle_combat_path_to_monsters_csv_file is None:
        print("ERROR: Could not find the monster database.")
        print("Expected this folder:")
        print(f"    {database_directory}")
        print("It must contain monsters_all_stats_homebrew.csv or .tsv.")
        raise SystemExit(1)

    monsters_all_stats_homebrew_dict = get_dict_from_csv_file(
        path_to_csv_file=combat_sim_cycle_combat_path_to_monsters_csv_file,
        tab_amount=tab_amount
    )

    # also gets overwritten by combat_sim_get_monster_list_thru_menu() later.
    list_that_contains_dictionaries_that_are_monsters = get_monster_list(
        spreadsheet_monsters_dict_in_question=monsters_all_stats_homebrew_dict
    )

    # this skips initiative and also monster selection
    if possible_skip_code == "skip_i":
        #skipping initative inputs
        pass
    else:
        list_that_contains_dictionaries_that_are_monsters = combat_sim_get_monster_list_thru_menu(
            spreadsheet_monsters_dict_in_question=monsters_all_stats_homebrew_dict
        )
        initiative_rolls_dictionary = take_initiative_roles()

    combat_sim_cycle_combat(
        initiative_rolls_dictionary=initiative_rolls_dictionary,
        list_that_contains_dictionaries_that_are_monsters=list_that_contains_dictionaries_that_are_monsters,
        show_prints=show_prints,
        tab_amount=tab_amount
    )

if __name__ == "__main__":
   combat_sim_master()