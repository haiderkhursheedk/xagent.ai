from stable_baselines3 import PPO
from rl_module import GameEnv
from vision_module import VisionModule
from interaction_module import InteractionModule

def main():
    # Initialize modules
    vision_module = VisionModule()
    interaction_module = InteractionModule()
    env = GameEnv()

    # Train RL agent
    model = PPO("CnnPolicy", env, verbose=1)
    model.learn(total_timesteps=100000)
    model.save("models/game_agent")

    # Test the agent
    obs = env.reset()
    while True:
        action, _states = model.predict(obs)
        obs, rewards, done, info = env.step(action)
        if done:
            obs = env.reset()

if __name__ == "__main__":
    main()