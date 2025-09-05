import BPM, random_model_from_points, stack_model
import matplotlib.pyplot as plt
import numpy as np
import json
import pandas as pd
sim_trial = 1000 #（１０００回やる）
 
#random model
 
model_1 = random_model_from_points.make_model_from_points(0)
 
for i in range(1, sim_trial): #モデル1個目かた1000個目までやってみる
 
    #make
    model = random_model_from_points.make_model_from_points(i)
 

    stacked_model = stack_model.stack_models(model_1, model)
    
    #BPM
    beam = BPM.execute_BPM(stacked_model)
    df_beam = pd.DataFrame(beam)
    df_beam.to_csv(f"beam/beam_stacked_{i}.csv", index=False, header=False)


    print("finished simmulation trial :", i)

