from abc import ABC, abstractmethod

import matplotlib.pyplot as plt


class Graph(ABC):
    def __init__(self):
        self._fig, self._ax = plt.subplots()
        self._ax.set_xlim(-1, 1)
        self._ax.set_ylim(-1, 1)
        self._ax.set_axis_off()
        self.points = []
        self._update()
    @abstractmethod
    def update(self): """Code to run on graph update"""
    def _update(self):
        self.update()
        self._fig.canvas.draw_idle()

class Point:
    def __init__(self, x: float, y: float, graph: Graph, color:str="crimson"):
        self.graph = graph
        self.graph.points.append(self)
        self.ax = graph._ax
        self.x, self.y = x, y
        self.dragging = False

        self.artist = self.ax.plot(
            [x],
            [y],
            "o",
            color=color,
            picker=True,
        )[0]

        canvas = self.ax.figure.canvas
        canvas.mpl_connect("pick_event", self._on_pick)
        canvas.mpl_connect("motion_notify_event", self._on_drag)
        canvas.mpl_connect("button_release_event", self._on_drop)

    def _on_pick(self, event):
        if event.artist is self.artist:
            self.dragging = True

    def _on_drop(self, event):
        self.dragging = False

    def _on_drag(self, event):
        if not self.dragging:
            return
        if event.inaxes != self.ax:
            return
        self.x = event.xdata
        self.y = event.ydata
        self.artist.set_data([self.x], [self.y])
        self.graph._update()
