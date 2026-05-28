import matplotlib.pyplot as plt
from tqdm import tqdm
import random
random.seed(0)


class User:
    def __init__(self, backoff, max_backoff):
        self.backoff = backoff
        self.max_backoff = max_backoff

    def reset_backoff(self):
        self.backoff = random.randint(0, self.max_backoff)

    def dec(self):
        if self.backoff > 0:
            self.backoff -= 1

    def ready_to_transmit(self):
        return self.backoff == 0


def backoff_user(max_backoff):
    return random.randint(0,max_backoff)


def run_simulation(n_users, num_of_slots, max_backoff):
    users = []
    for i in range(n_users):
        backoff = backoff_user(max_backoff)
        users.append(User(backoff, max_backoff))

    successful_slots = 0

    for j in range(num_of_slots):

        ready_users = [u for u in users if u.ready_to_transmit()]  # משתמשים שמוכנים לשדר

        if len(ready_users) == 1:  # הצלחה
            successful_slots += 1
            ready_users[0].reset_backoff()

        elif len(ready_users) > 1:  # התנגשויות
            for user in ready_users:
                user.reset_backoff()

        # המשתמשים שמחכים – מפחיתים חריץ
        for user in users:
            user.dec()

    throughput = successful_slots / num_of_slots
    return throughput

def func(n_max, num_of_slots, backoff_sizes):
    results = {}

    for backoff in backoff_sizes:
        throughputs = []
        for n in tqdm(range(n_max), desc=f"Backoff={backoff}"):
            t = run_simulation(n, num_of_slots, backoff)
            throughputs.append(t)
        results[backoff] = throughputs

    # ציור גרף
    plt.figure(figsize=(10, 6))
    for backoff, throughput_list in results.items():
        plt.plot(range(n_max), throughput_list, label=f"Backoff={backoff}")

    plt.xlabel("Number of Users")
    plt.ylabel("Throughput (successful slots / total slots)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


n_max = 65
num_of_slots = 50000
backoff_sizes = [8, 16, 32, 64, 128]

func(n_max, num_of_slots, backoff_sizes)
