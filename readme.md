# 🚗 Self-Driving Car using Reinforcement Learning

## 📌 Project Overview

This project demonstrates how an AI agent can learn autonomous driving behavior using **Reinforcement Learning (RL)** without any hardcoded rules. The agent is trained in a simulated environment to drive a car by learning from rewards and penalties through continuous interaction.

---

## 🎯 Problem Statement

Driving is a complex task that involves real-time decision-making in dynamic environments. Traditional rule-based systems require manually defining all possible scenarios, which is inefficient and not scalable.

---

## 💡 Proposed Solution

We use **Reinforcement Learning** to train an AI agent that learns optimal driving behavior through **trial-and-error**. Instead of explicitly programming driving logic, the model learns automatically from its experiences.

---

## 🧠 Core Concepts

| Component  | Description                              |
| ---------- | ---------------------------------------- |
| **State**  | Observation of environment (track image) |
| **Action** | Steering, acceleration, braking          |
| **Reward** | Feedback signal based on performance     |

The objective is to maximize cumulative reward over time.

---

## 🔄 System Architecture

```
Environment → Agent → Action → Reward → Learning → Repeat
```

---

## 🛠️ Technologies Used

* Python 🐍
* Gymnasium (Simulation Environment)
* Stable-Baselines3 (RL Library)
* NumPy
* Matplotlib
* TensorBoard (Visualization)

---

## 🎮 Environment

* **CarRacing-v3** from Gymnasium
* Provides:

  * Realistic track simulation
  * Physics-based car control
  * Built-in reward mechanism

---

## 🤖 Algorithm Used

### Proximal Policy Optimization (PPO)

* Stable and efficient RL algorithm
* Works well with continuous action spaces
* Prevents large policy updates for stable learning

---

## ⚙️ Project Structure

```
self-driving-rl/
│
├── src/
│   ├── train.py
│   ├── test_model.py
│   ├── before_model.py
│
├── models/
│   ├── ppo_car.zip
│   └── best/
│       └── best_model.zip
│
├── logs/
├── videos/
│   ├── before/
│   └── after/
│
└── README.md
```

---

## 🚀 How to Run

### 1. Create Virtual Environment

```
py -3.10 -m venv rl_env
rl_env\Scripts\activate
```

### 2. Install Dependencies

```
pip install gymnasium[box2d] stable-baselines3[extra] torch numpy matplotlib
pip install moviepy imageio imageio-ffmpeg
```

### 3. Train the Model

```
cd src
python train.py
```

### 4. Test the Model (Live Demo)

```
python test_model.py
```

### 5. Record Video

```
python test_model.py  # with RecordVideo enabled
```

### 6. Generate Before (Random Agent)

```
python before_model.py
```

---

## 📊 Results

* The agent initially behaves randomly
* Over time, it learns:

  * Lane following
  * Smooth turning
  * Avoiding off-track areas

### Key Metrics:

* Increasing reward 📈
* Decreasing randomness 📉
* Stable episode completion ✅

---

## 📈 Performance Visualization

TensorBoard is used to visualize training:

```
tensorboard --logdir=logs
```

Important graphs:

* `eval/mean_reward`
* `train/explained_variance`
* `train/std`
* `eval/mean_ep_length`

---

## 🎥 Demo

### Before Training ❌

* Random movement
* Frequent crashes
* No control

### After Training ✅

* Smooth driving
* Stays on track
* Learns optimal actions

---

## ⚠️ Challenges

* Training instability
* Reward fluctuations
* High computational time
* Hyperparameter tuning required

---

## 🚀 Future Scope

* Custom reward function for better control
* Multi-agent driving simulation
* Real-world autonomous vehicle integration
* Advanced perception (computer vision models)

---

## 🧠 Key Learning

* Reinforcement Learning enables autonomous decision-making
* Trial-and-error learning is powerful for complex tasks
* Proper reward design is crucial for performance

---

## 🏆 Conclusion

This project successfully demonstrates how an AI agent can learn to drive autonomously using reinforcement learning. It highlights the effectiveness of RL in solving real-world decision-making problems without explicit programming.

---

## 🎯 Key Statement

> "This project builds an AI agent that learns optimal driving behavior through interaction with a simulated environment using reward-based learning."

---

## 👨‍💻 Author

* Naveen Chnadra Devrari
* B.Tech CSE Student
* Passionate about AI & Full-Stack Development

---

## 📬 Contact

* Email: naveendevrari008@gmail.com
* GitHub: your-https://github.com/NaveenDevrari

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and feel free to contribute!
