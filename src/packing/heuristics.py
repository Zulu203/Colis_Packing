from typing import List, Tuple
from .models import Item, Container, Placement

def orientations(item: Item) -> List[Tuple[float, float, float]]:
    L, W, H = item.length, item.width, item.height
    perms = {(L,W,H),(L,H,W),(W,L,H),(W,H,L),(H,L,W),(H,W,L)}
    return list(perms)

def boxes_overlap(a: Placement, b: Placement) -> bool:
    return not (
        a.x + a.dx <= b.x or b.x + b.dx <= a.x or
        a.y + a.dy <= b.y or b.y + b.dy <= a.y or
        a.z + a.dz <= b.z or b.z + b.dz <= a.z
    )

def fits_in_container(p: Placement, c: Container) -> bool:
    return (p.x + p.dx <= c.length + 1e-9 and
            p.y + p.dy <= c.width + 1e-9 and
            p.z + p.dz <= c.height + 1e-9 and
            p.x >= -1e-9 and p.y >= -1e-9 and p.z >= -1e-9)

def can_place(p: Placement, placed: List[Placement], container: Container) -> bool:
    if not fits_in_container(p, container):
        return False
    for q in placed:
        if boxes_overlap(p, q):
            return False
    return True

def pack_single_container(items: List[Item], container: Container):
    items_sorted = sorted(items, key=lambda i: (i.volume, i.weight), reverse=True)
    placed: List[Placement] = []
    unplaced: List[Item] = []
    extreme_points: List[Tuple[float,float,float]] = [(0.0, 0.0, 0.0)]
    total_weight = 0.0

    for it in items_sorted:
        placed_this = False
        ori_list = orientations(it) if it.can_rotate else [(it.length, it.width, it.height)]
        for (ex,ey,ez) in list(extreme_points):
            for (dx,dy,dz) in ori_list:
                cand = Placement(it.id, ex, ey, ez, dx, dy, dz, (dx,dy,dz))
                if can_place(cand, placed, container) and total_weight + it.weight <= container.max_weight + 1e-9:
                    placed.append(cand)
                    total_weight += it.weight
                    placed_this = True
                    # generate new extreme points
                    new_points = [
                        (cand.x + cand.dx, cand.y, cand.z),
                        (cand.x, cand.y + cand.dy, cand.z),
                        (cand.x, cand.y, cand.z + cand.dz),
                    ]
                    for p in new_points:
                        if p not in extreme_points:
                            extreme_points.append(p)
                    extreme_points = [(x,y,z) for (x,y,z) in extreme_points
                                      if x <= container.length+1e-9 and y <= container.width+1e-9 and z <= container.height+1e-9]
                    break
            if placed_this:
                break
        if not placed_this:
            unplaced.append(it)

    return placed, unplaced, total_weight
