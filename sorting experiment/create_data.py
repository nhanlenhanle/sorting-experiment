import numpy as np

N = 1_000_000

# Integer arrays
int_asc = np.arange(N)
int_desc = int_asc[::-1]
int_rand = [np.random.randint(0, N, N) for _ in range(3)]

# Float arrays
float_asc = np.sort(np.random.random(N))
float_desc = float_asc[::-1]
float_rand = [np.random.random(N) for _ in range(3)]

# Save
np.save("data/int_asc.npy", int_asc)
np.save("data/int_desc.npy", int_desc)
for i in range(3):
    np.save(f"data/int_rand_{i+1}.npy", int_rand[i])

np.save("data/float_asc.npy", float_asc)
np.save("data/float_desc.npy", float_desc)
for i in range(3):
    np.save(f"data/float_rand_{i+1}.npy", float_rand[i])
