from typing import List, Dict, Any
from .models import Item, Container
from .heuristics import pack_single_container

def optimize(items: List[Item], container: Container, mode: str = "heuristic") -> Dict[str, Any]:
    placements, unplaced, total_weight = pack_single_container(items, container)
    used_volume = sum(p.dx * p.dy * p.dz for p in placements)
    container_volume = container.length * container.width * container.height
    fill_ratio = (used_volume / container_volume) * 100 if container_volume > 0 else 0.0
    return {
        "placements": placements,
        "unplaced": unplaced,
        "stats": {
            "total_items": len(items),
            "placed_items": len(placements),
            "unplaced_items": len(unplaced),
            "fill_ratio_pct": fill_ratio,
            "total_weight": total_weight,
        }
    }
