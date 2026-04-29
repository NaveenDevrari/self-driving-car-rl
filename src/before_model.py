from gymnasium.wrappers import RecordVideo
import gymnasium as gym
import numpy as np

# Create environment
env = gym.make("CarRacing-v3", render_mode="rgb_array")

# Record video
env = RecordVideo(env, "../videos/before", episode_trigger=lambda x: True)

obs, _ = env.reset()

done = False

while not done:
    # 🔥 RANDOM ACTION (untrained behavior)
    action = env.action_space.sample()
    
    obs, reward, done, truncated, _ = env.step(action)

    if truncated:
        break

env.close()