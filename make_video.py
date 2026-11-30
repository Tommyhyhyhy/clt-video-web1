"""Tao video static/video/clt_simulation.mp4 bang NumPy + Matplotlib.

Chay mot lan o may ca nhan (can: pip install numpy matplotlib imageio-ffmpeg):
    python make_video.py
"""
import matplotlib
matplotlib.use("Agg")
import imageio_ffmpeg
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter

plt.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()

rng = np.random.default_rng(0)
N_VALUES = [1, 2, 5, 10, 30, 100]
REPEATS = 5000
MU, SIGMA = 1.0, 1.0  # phan phoi mu (exponential) voi lambda = 1

fig, ax = plt.subplots(figsize=(8, 4.5), dpi=100)
writer = FFMpegWriter(fps=10, codec="libx264",
                      extra_args=["-pix_fmt", "yuv420p"])
x = np.linspace(-4, 4, 200)
normal_pdf = np.exp(-x ** 2 / 2) / np.sqrt(2 * np.pi)

with writer.saving(fig, "static/video/clt_simulation.mp4", dpi=100):
    for n in N_VALUES:
        means = rng.exponential(MU, size=(REPEATS, n)).mean(axis=1)
        z = (means - MU) / (SIGMA / np.sqrt(n))
        for step in range(1, 21):  # moi n: 20 khung hinh, tang dan so mau
            ax.clear()
            ax.hist(z[: step * REPEATS // 20], bins=60, range=(-4, 4),
                    density=True, color="#0b79d0", alpha=0.75)
            ax.plot(x, normal_pdf, color="crimson", lw=2, label="N(0, 1)")
            ax.set(xlim=(-4, 4), ylim=(0, 0.9),
                   title=f"CLT voi phan phoi mu: n = {n}",
                   xlabel="Z_n = (trung binh mau - mu) / (sigma / sqrt(n))",
                   ylabel="Mat do")
            ax.legend(loc="upper right")
            fig.tight_layout()
            writer.grab_frame()

print("Da tao static/video/clt_simulation.mp4")
