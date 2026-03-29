#!/usr/bin/env python3
"""bezier_curve - Bezier curves: quadratic, cubic, and N-point with de Casteljau."""
import sys, json, math

def lerp(a, b, t):
    return tuple(a[i]*(1-t) + b[i]*t for i in range(len(a)))

def de_casteljau(points, t):
    pts = list(points)
    while len(pts) > 1:
        pts = [lerp(pts[i], pts[i+1], t) for i in range(len(pts)-1)]
    return pts[0]

def bezier_points(control_pts, n=50):
    return [de_casteljau(control_pts, t/n) for t in range(n+1)]

def bezier_length(control_pts, n=100):
    pts = bezier_points(control_pts, n)
    return sum(math.sqrt(sum((pts[i+1][j]-pts[i][j])**2 for j in range(len(pts[0])))) for i in range(len(pts)-1))

def split_bezier(control_pts, t):
    n = len(control_pts); layers = [list(control_pts)]
    for _ in range(n-1):
        prev = layers[-1]
        layers.append([lerp(prev[i], prev[i+1], t) for i in range(len(prev)-1)])
    left = [layers[i][0] for i in range(n)]
    right = [layers[n-1-i][i] for i in range(n)]
    return left, right

def curvature(control_pts, t, dt=0.001):
    p0 = de_casteljau(control_pts, max(0, t-dt))
    p1 = de_casteljau(control_pts, t)
    p2 = de_casteljau(control_pts, min(1, t+dt))
    dx1, dy1 = p1[0]-p0[0], p1[1]-p0[1]
    dx2, dy2 = p2[0]-p1[0], p2[1]-p1[1]
    cross = dx1*dy2 - dy1*dx2
    speed = math.sqrt(dx1**2+dy1**2) * dt
    return cross / (speed**3) if speed > 1e-10 else 0

def main():
    print("Bezier curve demo\n")
    quad = [(0,0),(1,2),(2,0)]
    cubic = [(0,0),(0,2),(2,2),(2,0)]
    print(f"  Quadratic at t=0.5: {tuple(round(x,3) for x in de_casteljau(quad, 0.5))}")
    print(f"  Cubic at t=0.5: {tuple(round(x,3) for x in de_casteljau(cubic, 0.5))}")
    print(f"  Quad length: {bezier_length(quad):.4f}")
    print(f"  Cubic length: {bezier_length(cubic):.4f}")
    left, right = split_bezier(cubic, 0.5)
    print(f"  Split at 0.5: left={[tuple(round(x,2) for x in p) for p in left]}")
    print(f"  Curvature at 0.5: {curvature(cubic, 0.5):.4f}")

if __name__ == "__main__":
    main()
