import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.vec_env import DummyVecEnv
from stable_baselines3.common.callbacks import EvalCallback

def make_env():
    return gym.make("CarRacing-v3")

# Training environment
env = DummyVecEnv([make_env])

# 🔥 IMPORTANT: apply same wrapper automatically (SB3 does this internally)

# Evaluation environment
eval_env = DummyVecEnv([make_env])

# Load model
model = PPO.load("../models/ppo_car", env=env)

# 🔥 FIX: DO NOT manually change clip_range

# Eval callback
eval_callback = EvalCallback(
    eval_env,
    best_model_save_path="../models/best/",
    log_path="../logs/",
    eval_freq=10000,
    deterministic=True,
    render=False
)

# Train
model.learn(
    total_timesteps=100000,   # keep smaller for graphs
    reset_num_timesteps=False,
    callback=eval_callback
)

# Save
model.save("../models/ppo_car")