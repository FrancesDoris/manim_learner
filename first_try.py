from manim import *
import numpy as np


class SierpinskiTriangle(Scene):
    """使用 ManimCE 原生 API 生成并动画化谢尔宾斯基三角形。

    说明：
    - 不使用外部命令调用 manim；通过脚本定义 Scene，由 manim CLI 加载。
    - 为避免 Transform 对不同结构的 VGroup 对象进行点对点对齐时抛出错误，使用 FadeOut/Create
      来平滑替换不同层级的分形集合。
    """

    def generate_triangles(self, points, level):
        """递归生成给定层级的所有三角形，返回一个 VGroup。

        points: 三个顶点的可迭代对象（每个为 array-like 长度为3）
        level: 递归深度（0 表示仅返回一个三角形）
        """
        if level == 0:
            # 叶子：一个填充三角形
            return VGroup(Polygon(*points, color=WHITE, fill_opacity=0.9, stroke_width=1))

        # 计算三个中点
        mid = []
        for i in range(3):
            a = np.array(points[i])
            b = np.array(points[(i + 1) % 3])
            mid.append((a + b) / 2)

        # 三个子三角形的顶点列表
        tris = [
            [points[0], mid[0], mid[2]],
            [mid[0], points[1], mid[1]],
            [mid[2], mid[1], points[2]],
        ]

        group = VGroup()
        for t in tris:
            group.add(self.generate_triangles(t, level - 1))
        return group

    def construct(self):
        # 标题
        title = Text("谢尔宾斯基三角形", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))

        # 初始三角形顶点（在平面坐标系中的位置）
        base_points = [
            np.array([-3, -2, 0]),
            np.array([3, -2, 0]),
            np.array([0, 2, 0]),
        ]

        max_level = 5
        current_group = None
        current_text = None

        for level in range(max_level + 1):
            new_group = self.generate_triangles(base_points, level)
            # 给不同层级添加一点颜色变化，便于观察（可选）
            # 通过对所有子三角形进行遍历设置渐变色
            for i, sub in enumerate(new_group):
                # 颜色从浅灰到白渐变
                sub.set_fill(color=interpolate_color(
                    YELLOW, RED, i / max(1, len(new_group) - 1)), opacity=0.6)

            level_text = Text(f"层级: {level}", font_size=24).to_corner(DR)

            if current_group is None:
                # 初始显示
                self.play(Create(new_group), run_time=1.5)
                self.play(Write(level_text))
            else:
                # 平滑替换：淡出旧的，创建新的，这避免了 Transform 在结构不同的 VGroup 上对齐失败
                self.play(FadeOut(current_group), FadeOut(
                    current_text), run_time=0.8)
                self.play(Create(new_group), Write(level_text), run_time=1.2)

            current_group = new_group
            current_text = level_text
            self.wait(0.5)

        self.wait(2)


if __name__ == "__main__":
    import os
    os.system("manim  first_try.py SierpinskiTriangle")
