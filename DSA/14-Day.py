# kinetic Lissajous & particle wave canvas

import math
import random
import tkinter as tk


class KineticWaveUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Kinetic Lissajous & Particle Field")
        self.width = 900
        self.height = 600
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.configure(bg="#07090f")

        self.canvas = tk.Canvas(
            root,
            width=self.width,
            height=self.height,
            bg="#07090f",
            highlightthickness=0,
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Simulation state
        self.t = 0.0
        self.hue = 0.0
        self.mode = 1  # 1 = attractor pull, -1 = repel wave
        self.paused = False
        self.mouse_x = self.width / 2
        self.mouse_y = self.height / 2
        self.mouse_active = False

        # Create floating particles with home orbits
        self.num_particles = 140
        self.particles = []
        for i in range(self.num_particles):
            angle = (2 * math.pi * i) / self.num_particles
            radius = random.uniform(70, 240)
            self.particles.append(
                {
                    "angle": angle,
                    "radius": radius,
                    "speed": random.uniform(0.008, 0.022)
                    * (1 if i % 2 == 0 else -1),
                    "x": self.width / 2 + math.cos(angle) * radius,
                    "y": self.height / 2 + math.sin(angle) * radius,
                    "vx": 0.0,
                    "vy": 0.0,
                    "size": random.uniform(2.0, 4.5),
                }
            )

        # Bindings
        self.canvas.bind("<Motion>", self.on_mouse_move)
        self.canvas.bind("<Leave>", self.on_mouse_leave)
        self.canvas.bind("<Button-1>", self.toggle_mode)
        self.root.bind("<space>", self.toggle_pause)
        self.root.bind("r", self.reset_particles)

        self.animate()

    def on_mouse_move(self, event):
        self.mouse_x, self.mouse_y = event.x, event.y
        self.mouse_active = True

    def on_mouse_leave(self, _event):
        self.mouse_active = False

    def toggle_mode(self, _event):
        self.mode *= -1

    def toggle_pause(self, _event):
        self.paused = not self.paused

    def reset_particles(self, _event):
        cx, cy = self.width / 2, self.height / 2
        for p in self.particles:
            p["x"] = cx + math.cos(p["angle"]) * p["radius"]
            p["y"] = cy + math.sin(p["angle"]) * p["radius"]
            p["vx"] = 0.0
            p["vy"] = 0.0

    @staticmethod
    def hsv_to_hex(h: float, s: float = 0.85, v: float = 0.98) -> str:
        h = h % 1.0
        i = int(h * 6.0)
        f = (h * 6.0) - i
        p = v * (1.0 - s)
        q = v * (1.0 - f * s)
        t = v * (1.0 - (1.0 - f) * s)
        r, g, b = [
            (v, t, p),
            (q, v, p),
            (p, v, t),
            (p, q, v),
            (t, p, v),
            (v, p, q),
        ][i % 6]
        return f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"

    def animate(self):
        if not self.paused:
            self.t += 0.025
            self.hue = (self.hue + 0.002) % 1.0

        self.canvas.delete("all")
        cx, cy = self.width / 2, self.height / 2
        primary_color = self.hsv_to_hex(self.hue)
        secondary_color = self.hsv_to_hex((self.hue + 0.33) % 1.0)

        # Draw morphing Lissajous ribbon
        ribbon_points = []
        steps = 180
        freq_x = 3 + 0.4 * math.sin(self.t * 0.35)
        freq_y = 2 + 0.4 * math.cos(self.t * 0.28)
        for s in range(steps + 1):
            theta = (2 * math.pi * s) / steps
            px = cx + math.sin(freq_x * theta + self.t) * 210
            py = cy + math.sin(freq_y * theta + self.t * 0.7) * 150
            ribbon_points.extend([px, py])

        self.canvas.create_line(
            ribbon_points,
            fill=secondary_color,
            width=2,
            smooth=True,
        )

        # Update and draw particles + nearby constellation threads
        for p in self.particles:
            if not self.paused:
                p["angle"] += p["speed"]
                target_x = cx + math.cos(p["angle"]) * p["radius"]
                target_y = cy + math.sin(p["angle"]) * p["radius"]

                # Spring pull back toward orbital path
                ax = (target_x - p["x"]) * 0.015
                ay = (target_y - p["y"]) * 0.015

                # Cursor influence
                if self.mouse_active:
                    dx = self.mouse_x - p["x"]
                    dy = self.mouse_y - p["y"]
                    dist_sq = dx * dx + dy * dy + 400.0
                    force = (self.mode * 2600.0) / dist_sq
                    ax += (dx / math.sqrt(dist_sq)) * force
                    ay += (dy / math.sqrt(dist_sq)) * force

                p["vx"] = (p["vx"] + ax) * 0.92
                p["vy"] = (p["vy"] + ay) * 0.92
                p["x"] += p["vx"]
                p["y"] += p["vy"]

        # Draw subtle connections between close particles
        for i in range(self.num_particles):
            p1 = self.particles[i]
            for j in range(i + 1, self.num_particles):
                p2 = self.particles[j]
                dx = p1["x"] - p2["x"]
                dy = p1["y"] - p2["y"]
                if dx * dx + dy * dy < 3200:  # ~56px proximity
                    self.canvas.create_line(
                        p1["x"], p1["y"], p2["x"], p2["y"],
                        fill="#1e293b", width=1
                    )

        for p in self.particles:
            r = p["size"]
            self.canvas.create_oval(
                p["x"] - r, p["y"] - r, p["x"] + r, p["y"] + r,
                fill=primary_color, outline=""
            )

        # Minimal HUD
        mode_label = "ATTRACT" if self.mode == 1 else "REPEL"
        status_label = "PAUSED" if self.paused else "LIVE"
        hud_text = (
            f"{status_label}  |  CURSOR MODE: {mode_label} (Click canvas)  |  "
            f"SPACE: Pause  |  R: Reset"
        )
        self.canvas.create_text(
            18, 18, anchor="nw", text=hud_text,
            fill="#94a3b8", font=("Consolas", 10)
        )

        self.root.after(16, self.animate)


if __name__ == "__main__":
    window = tk.Tk()
    KineticWaveUI(window)
    window.mainloop()