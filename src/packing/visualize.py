import plotly.graph_objects as go
from typing import List
from .models import Placement, Container

def fig_container(container: Container, placements: List[Placement]):
    fig = go.Figure()

    L, W, H = container.length, container.width, container.height
    edges = [
        ((0,0,0),(L,0,0)), ((0,0,0),(0,W,0)), ((0,0,0),(0,0,H)),
        ((L,W,0),(0,W,0)), ((L,W,0),(L,0,0)), ((L,W,0),(L,W,H)),
        ((0,W,H),(0,0,H)), ((0,W,H),(0,W,0)), ((0,W,H),(L,W,H)),
        ((L,0,H),(0,0,H)), ((L,0,H),(L,0,0)), ((L,0,H),(L,W,H)),
    ]
    for (a,b) in edges:
        fig.add_trace(go.Scatter3d(
            x=[a[0], b[0]], y=[a[1], b[1]], z=[a[2], b[2]],
            mode="lines", line=dict(width=2), showlegend=False, hoverinfo="skip"
        ))

    for p in placements:
        x0,y0,z0 = p.x, p.y, p.z
        x1,y1,z1 = p.x+p.dx, p.y+p.dy, p.z+p.dz
        xs = [x0,x1,x1,x0,x0,x1,x1,x0]
        ys = [y0,y0,y1,y1,y0,y0,y1,y1]
        zs = [z0,z0,z0,z0,z1,z1,z1,z1]
        i = [0,0,0,1,1,2,2,3,4,4,5,6]
        j = [1,2,3,2,3,3,0,0,5,6,6,7]
        k = [2,3,0,5,6,7,4,5,6,7,4,4]
        fig.add_trace(go.Mesh3d(x=xs,y=ys,z=zs,i=i,j=j,k=k,opacity=0.5,name=p.item_id))

    fig.update_layout(scene=dict(
        xaxis_title="L", yaxis_title="l", zaxis_title="h",
        aspectmode="data"
    ), margin=dict(l=0,r=0,t=30,b=0), title="Rangement du conteneur")
    return fig
