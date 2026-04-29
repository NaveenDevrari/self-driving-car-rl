import gymnasium as gym
from stable_baselines3 import PPO

# 🔥 Use human mode for live display
env = gym.make("CarRacing-v3", render_mode="human")

# Load best model
model = PPO.load("../models/best/best_model")

obs, _ = env.reset()

while True:
    action, _ = model.predict(obs, deterministic=True)
    obs, reward, done, truncated, _ = env.step(action)

    if done or truncated:
        obs, _ = env.reset()