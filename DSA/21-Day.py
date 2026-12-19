# Polar-coordinate plasma

import math
import tkinter as tk


class PolarKaleidoscopeUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Polar Interference Kaleidoscope")
        self.w = 540
        self.h = 540
        self.scale = 2  # Render at half-res, zoom 2x for crisp retro-glass speed
        self.gw = self.w // self.scale
        self.gh = self.h // self.scale

        self.root.geometry(f"{self.w}x{self.h}")
        self.root.configure(bg="#05060a")

        self.canvas = tk.Canvas(
            root, width=self.w, height=self.h, bg="#05060a", highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.raw_img = tk.PhotoImage(width=self.gw, height=self.gh)
        self.img = self.raw_img.zoom(self.scale, self.scale)
        self.canvas_img = self.canvas.create_image(0, 0, anchor="nw", image=self.img)

        # Precompute polar lookup tables (angle & radius from center)
        cx, cy = self.gw / 2.0, self.gh / 2.0
        self.angles = []
        self.radii = []
        for y in range(self.gh):
            row_a = []
            row_r = []
            dy = y - cy
            for x in range(self.gw):
                dx = x - cx
                row_a.append(math.atan2(dy, dx))
                row_r.append(math.hypot(dx, dy))
            self.angles.append(row_a)
            self.radii.append(row_r)

        self.t = 0.0
        self.slices = 8
        self.warp_x = 0.0
        self.warp_y = 0.0
        self.paused = False

        self.canvas.bind("<Motion>", self.on_motion)
        self.root.bind("<Up>", lambda _e: self.change_slices(1))
        self.root.bind("<Down>", lambda _e: self.change_slices(-1))
        self.root.bind("<space>", self.toggle_pause)

        self.hud = self.canvas.create_text(
            12,
            12,
            anchor="nw",
            fill="#e2e8f0",
            font=("Consolas", 10),
            text="",
        )
        self.tick()

    def on_motion(self, event):
        self.warp_x = (event.x / self.w - 0.5) * 4.0
        self.warp_y = (event.y / self.h - 0.5) * 4.0

    def change_slices(self, delta: int):
        self.slices = max(3, min(18, self.slices + delta))

    def toggle_pause(self, _event):
        self.paused = not self.paused

    @staticmethod
    def palette_rgb(v: float):
        # Smooth tri-phase cosine palette (iq-style)
        r = int((0.5 + 0.5 * math.cos(6.28318 * (v + 0.00))) * 255)
        g = int((0.5 + 0.5 * math.cos(6.28318 * (v + 0.33))) * 255)
        b = int((0.5 + 0.5 * math.cos(6.28318 * (v + 0.67))) * 255)
        return r, g, b

    def render_frame(self):
        sector = (2.0 * math.pi) / self.slices
        half_sector = sector / 2.0
        t = self.t
        wx, wy = self.warp_x, self.warp_y

        lines = []
        for y in range(self.gh):
            row_a = self.angles[y]
            row_r = self.radii[y]
            pixels = []
            for x in range(self.gw):
                # Fold angle into mirrored symmetry wedge
                ang = (row_a[x] + t * 0.35) % sector
                if ang > half_sector:
                    ang = sector - ang

                r = row_r[x] * 0.065
                wave = (
                    0.45 * math.sin(r * 2.2 - t * 1.9 + wx)
                    + 0.35 * math.cos(ang * self.slices * 1.5 + r * 1.1 + wy)
                    + 0.20 * math.sin((r + ang * 4.0) - t * 1.1)
                )
                color_t = (wave * 0.5 + 0.5 + t * 0.08) % 1.0
                cr, cg, cb = self.palette_rgb(color_t)
                pixels.append(f"#{cr:02x}{cg:02x}{cb:02x}")
            lines.append("{" + " ".join(pixels) + "}")

        self.raw_img.put(" ".join(lines))
        self.img = self.raw_img.zoom(self.scale, self.scale)
        self.canvas.itemconfigure(self.canvas_img, image=self.img)
        self.canvas.tag_raise(self.hud)

        state = "PAUSED" if self.paused else "LIVE"
        self.canvas.itemconfigure(
            self.hud,
            text=f"{state} | SLICES: {self.slices} (Up/Down) | Move mouse: Warp | Space: Pause",
        )

    def tick(self):
        if not self.paused:
            self.t += 0.08
        self.render_frame()
        self.root.after(35, self.tick)


if __name__ == "__main__":
    root = tk.Tk()
    PolarKaleidoscopeUI(root)
    root.mainloop()