import gym
env = gym.make('CartPole-v0')
observation = env.reset()

class PID:
    def __init__(self):
        self.actions = []
        self.rewards = []
        self.changes = []

        self.p_control = 1
        self.i_control = 1
        self.d_control = 1

    def get_output(self, obs):


        action = 0

        if action > 0.5:
            action = 1
        else:
            action = 0
        return action

for i_episode in range(20):
    observation = env.reset()
    for t in range(100):
        env.render()
        print(observation)
        action = env.action_space.sample()
        observation, reward, done, info = env.step(action)
        if done:
            print("Episode finished after {} timesteps".format(t+1))
            break
env.close()