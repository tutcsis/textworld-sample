Try the code through `python interactive mode`.

### 1. Init: initiate the game through textworld package

```py
from sample import * # NOTE: Read the code in sample.py yourself
game_file = "games/sample/tw-iqa-cleanup-objects6-take6-rooms2-train-KK7MSB1xhXpGspdl.ulx"
env = init_env(game_file)
```

### 2. Reset: get the first observation & admissible commands

```py
obs, info = env.reset()
print(obs)
beautiful_print_admissible_commands(info['admissible_commands'])
```

Check the inventory if you need:

```py
print(info['inventory'])
```

### 3. Act: take the action then get new observation & admissible commands 

```py
action = 'take brown cap from BBQ'
obs, reward, done, info = env.step(action)
```

* `reward`: instant reward when you make an important action. E.g., put the shoes into shoesbox.
* `done`: `True` if the game is over, no actions can make anymore.

```py
print(obs)
beautiful_print_admissible_commands(info)
```

### Extra: try get your first reward through codes below

```py
obs, reward, done, info = env.step('go east')
obs, reward, done, info = env.step('put brown cap on hat rack')
assert reward == 1
```

Try to finish the game and check the observation.