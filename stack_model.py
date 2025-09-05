import numpy as np

def stack_models(model1, model):

    # Extract the lower half of model1 along the z-axis
    lower_half_model1 = model1[:, :, :128]

    # Extract the upper half of model along the z-axis
    upper_half_model = model[:, :, 128:]

    # Combine the two halves along the z-axis
    hybrid_model = np.concatenate((lower_half_model1, upper_half_model), axis=2)

    return hybrid_model