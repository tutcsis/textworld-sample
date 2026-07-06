from textworld import EnvInfos, gym

MAX_STEP = 100

def init_env(game_file):
    requested_infos = EnvInfos(description=True, 
                               inventory=True,
                               admissible_commands=True, 
                               objective=False,
                               # verbs=True, command_templates=True,
                               entities=True, 
                               max_score=True, 
                               won=True, 
                               score=True,
                               moves = True,
                               lost=True) 
    env_id = gym.register_games([game_file], requested_infos, max_episode_steps = MAX_STEP)
    env = gym.make(env_id)
    return env

def default_env():
    # need to be ulx or z8 file
    game_file = "games/sample/tw-iqa-cleanup-objects6-take6-rooms2-train-KK7MSB1xhXpGspdl.ulx"
    return init_env(game_file)

def beautiful_print_admissible_commands(admissible_commands):
    print("Admissible commands:")
    for i, command in enumerate(admissible_commands):
        print(f"{i+1}. {command}")