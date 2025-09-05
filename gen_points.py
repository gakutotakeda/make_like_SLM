import numpy as np
import random
import os

# 保存先ディレクトリ
save_dir = "model_points_2/random"
os.makedirs(save_dir, exist_ok=True)

# モデルパラメータ
dx = 0.1333e-6  # voxel size [m]
dy = 0.1333e-6
dz = 0.1333e-6

x_size = dx * 376  # 50 µm
y_size = dy * 376
z_size = dz * 7500  # 1 mm

r_cell = 0.4  # particle radius [µm]
num_spheres = int(4.725e5)  # number of particles
num_patterns = 100  # 保存するパターン数

# モデル内にランダムに点を生成して保存
for sim_trial in range(num_patterns):
    rand_points = []
    excluded = set()

    # 範囲設定 (µm単位)
    x_range = (-x_size*1e6/2 + r_cell, x_size*1e6/2 - r_cell)
    y_range = (-y_size*1e6/2 + r_cell, y_size*1e6/2 - r_cell)
    z_range = (0 + r_cell, z_size*1e6 - r_cell)

    # 重複防止の簡易処理（球体内マージン）
    radius = int(r_cell*2)  # μm単位で概算

    while len(rand_points) < num_spheres:
        x = random.uniform(*x_range)
        y = random.uniform(*y_range)
        z = random.uniform(*z_range)

        # 単純に set に入れることで重複回避（ざっくり）
        key = (round(x,3), round(y,3), round(z,3))
        if key in excluded:
            continue
        rand_points.append([x, y, z])
        excluded.add(key)

    rand_points = np.array(rand_points, dtype=np.float32)
    np.save(f"{save_dir}/random_{sim_trial}.npy", rand_points)
  