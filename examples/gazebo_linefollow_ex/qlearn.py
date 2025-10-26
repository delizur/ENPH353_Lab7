import random
import pickle
import csv


class QLearn:
    def __init__(self, actions, epsilon, alpha, gamma):
        self.q = {}
        self.epsilon = epsilon  # exploration constant
        self.alpha = alpha      # discount constant
        self.gamma = gamma      # discount factor
        self.actions = actions

    def loadQ(self, filename):
        '''
        Load the Q state-action values from a pickle file.
        '''
        
        # Loads q from a pickle file
        try:
            with open(filename, 'rb') as file:
                self.q = pickle.load(file)
            print("Loaded file: {}".format(filename+".pickle"))
        except FileNotFoundError:
            print("Error: The file '{filename}' was not found.")
        except Exception as e:
            print(f"An error occurred while loading the pickle file: {e}")

    def saveQ(self, filename):
        '''
        Save the Q state-action values in a pickle file.
        '''
        # Dumps current q to a pickle file
        with open(filename, 'wb') as file:
            pickle.dump(self.q, file, protocol = pickle.HIGHEST_PROTOCOL)

        print("Wrote to file: {}".format(filename+".pickle"))


        # Writes current q to a csv file
        # fieldnames = ["State", "Action", "Reward"]
        # csv_filename = filename+".csv"

        # with open(csv_filename, mode='w', newline='') as file:
        #     writer = csv.DictWriter(file, fieldnames = fieldnames)
        #     writer.writeheader()
        #     writer.writerows(self.q)
        
        # print("Wrote to file: {}".format(filename+".csv"))




    def getQ(self, state, action):
        '''
        @brief returns the state, action Q value or 0.0 if the value is 
            missing
        '''
        return self.q.setdefault((state, action), 0.0)

    def chooseAction(self, state, return_q=False):
        '''
        @brief returns a random action epsilon % of the time or the action 
            associated with the largest Q value in (1-epsilon)% of the time
        '''
        # TODO: Implement exploration vs exploitation
        #    if we need to take a random action:
        #       * return a random action
        #    else:
        #       * determine which action has the highest Q value for the state 
        #          we are in.
        #       * address edge cases - what if 2 actions have the same max Q 
        #          value?
        #       * return the action with highest Q value
        #
        # NOTE: if return_q is set to True return (action, q) instead of
        #       just action

        # THE NEXT LINES NEED TO BE MODIFIED TO MATCH THE REQUIREMENTS ABOVE 

        # Create a random float btwn 0.0 and 1.0
        random_float = random.random()
        
        # If the robot should explore, choose a random action
        if random_float < self.epsilon:
            return random.choice(self.actions)      
        
        # Otherwise, determine best action
        else:
            # Define the best action, list of best actions (if multiple), and the reward of the best action
            bestAction = self.actions[0]
            bestActions = []
            bestActionQ = self.getQ(state, bestAction)
            sameQ = 0

            # Iterate over possible actions (start from i = 1 since default bestAction is i=0)
            for i in range(1, len(self.actions)):
                # If the reward is greater than the current bestAction reward, update it
                if self.getQ(state, self.actions[i]) > bestActionQ:
                    bestAction = self.actions[i]
                    bestActionQ = self.getQ(state, bestAction)
                    sameQ = 0
                # If reward is the same as current best, update the sameQ counter
                if self.getQ(state, self.actions[i]) == bestActionQ:
                    sameQ += 1

            # If there is only one best action, return it
            if sameQ == 0:
                return bestAction

            # If there is more than one best action, find all the best actions and return a random one
            else:
                for i in self.actions:
                    if self.getQ(state, bestAction) == bestActionQ:
                        bestActions.append(self.actions[i])
                return random.choice(bestActions)

    def learn(self, state1, action1, reward, state2):
        '''
        @brief updates the Q(state,value) dictionary using the bellman update
            equation
        '''
        # TODO: Implement the Bellman update function:
        #     Q(s1, a1) += alpha * [reward(s1,a1) + gamma* max(Q(s2)) - Q(s1,a1)]
        # 
        # NOTE: address edge cases: i.e. 
        # 
        # Find Q for current (state1, action1)
        # Address edge cases what do we want to do if the [state, action]
        #       is not in our dictionary?
        # Find max(Q) for state2
        # Update Q for (state1, action1) (use discount factor gamma for future 
        #   rewards)

        # THE NEXT LINES NEED TO BE MODIFIED TO MATCH THE REQUIREMENTS ABOVE
        self.getQ(state1,action1)   # Ensures Q exists
        self.q[(state1,action1)] += self.alpha * (reward + self.gamma * max([self.getQ(state2, action) for action in self.actions]) - self.getQ(state1,action1))
        print("NEW Q")
        print(self.q[(state1,action1)])
  

        
