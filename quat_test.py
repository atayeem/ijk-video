from manim import * # type: ignore
import itertools as it
from manim.typing import * # type: ignore

class ThreeSphere:
    def __init__(self, r=1.0, )

class Quaternion:
    def __init__(self, r: float, i: float, j: float, k: float):
        self.r = r
        self.i = i
        self.j = j
        self.k = k
    
    def __iter__(self):
        yield self.r
        yield self.i
        yield self.j
        yield self.k

    def __mul__(self, q2: Quaternion | float | int) -> Quaternion:
        w1, x1, y1, z1 = self
        if type(q2) is Quaternion:
            w2, x2, y2, z2 = q2
            w = w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2
            x = w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2
            y = w1 * y2 + y1 * w2 + z1 * x2 - x1 * z2
            z = w1 * z2 + z1 * w2 + x1 * y2 - y1 * x2
            return Quaternion(w, x, y, z)
        elif type(q2) is float or type(q2) is int:
            return Quaternion(w1 * q2, x1 * q2, y1 * q2, z1 * q2)
        else:
            raise ValueError("Must multiply quaternion by real or quaternion")

    def __add__(self, q2: Quaternion):
        w1, x1, y1, z1 = self
        w2, x2, y2, z2 = q2
        return Quaternion(w1 + w2, x1 + x2, y1 + y2, z1 + z2)
    
    def stereo_project(self) -> Point3D:
        w, x, y, z = self
        return np.array([x, y, z]) / (1 + w)


def stereo_project_point(point, axis=0, r=1, max_norm=10000):
    point = fdiv(point * r, point[axis] + r)
    point[axis] = 0
    norm = get_norm(point)
    if norm > max_norm:
        point *= max_norm / norm
    return point


def stereo_project(mobject: Mobject, axis=0, r=1, outer_r=10, **kwargs):
    epsilon = 1
    for submob in mobject.family_members_with_points():
        points = submob.get_points()
        n = len(points)
        for i in range(n):
            if points[i, axis] == -r:
                js = it.chain(
                    range(i + 1, n),
                    range(i - 1, -1, -1)
                )
                for j in js:
                    if points[j, axis] == -r:
                        continue
                    else:
                        vect = points[j] - points[i]
                        points[i] += epsilon * vect
                        break
        submob.apply_function(
            lambda p: stereo_project_point(p, axis, r, **kwargs)
        )

    return mobject

class Test(ThreeDScene):
    def construct(self):
        self.camera.set_phi(25*DEGREES)
        self.camera.set_theta(45*DEGREES)
        self.add(ThreeDAxes())
        s = Sphere(ORIGIN, 1, (12, 12)).set_opacity(0.5).set_color_by_gradient(GREEN, PURE_CYAN, BLUE)
        # self.play(Rotate(s, 360*DEGREES, UP), run_time=8, rate_func=linear)
        ss = s.copy()
        stereo_project(ss)
        self.play(Transform(s, ss), run_time=8, rate_func=linear)
