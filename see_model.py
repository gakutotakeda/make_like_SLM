import numpy as np
import homcloud.interface as hc
import homcloud.plotly_3d as p3d
import plotly.graph_objects as go
import numpy as np

def show_model(model):
    
    def for_display(v):
        if v == 0:
            return 0.1
        elif v == 1:
            return 1 

    model = np.vectorize(for_display)(model).astype(float)

    fig = go.Figure(data=[p3d.Bitmap3d(model)], layout=dict(scene=p3d.SimpleScene()))
    fig.update_traces(opacity=0.5, selector=dict(type="mesh3d"))
    fig.show()