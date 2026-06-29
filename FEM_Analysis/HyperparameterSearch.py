import json
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl


def goldensection(squared_errors=None):

    if not squared_errors:
        with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\SquaredErrors.json", 'r') as f:
            squared_errors = json.load(f)

    min_error = -1

    c1 = []
    c2 = []
    c3 = []
    num_div = []
    sqerr = []

    for params in squared_errors:
        if min_error < 0 or params["Squared Error"] < min_error:
            min_params = params
            min_error = params["Squared Error"]
        c1.append(params["c1"])
        c2.append(params["c2"])
        c3.append(params["c3"])
        num_div.append(params["Number of Divergence"])
        sqerr.append(params["Squared Error"])

    return {"c1": min_params["c1"], "c2": min_params["c2"], "c3": min_params["c3"]}


if __name__ == "__main__":

    with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\SquaredErrors.json", 'r') as f:
        squared_errors = json.load(f)

    min_error = -1

    c1 = []
    c2 = []
    c3 = []
    num_div = []
    sqerr = []

    for params in squared_errors:
        if min_error < 0 or params["Squared Error"] < min_error:
            min_params = params
            min_error = params["Squared Error"]
        c1.append(params["c1"])
        c2.append(params["c2"])
        c3.append(params["c3"])
        num_div.append(params["Number of Divergence"])
        sqerr.append(params["Squared Error"])

    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")
    scatt = ax.scatter(c1, c2, c3, c=sqerr, cmap="RdYlGn_r", norm=mpl.colors.LogNorm(vmin=min(sqerr), vmax=max(sqerr)))
    fig.colorbar(scatt)

    print("New Searchpoint:\nC1: {0:.5f}\nC2: {1:.5f}\nC3: {2:.5f}"
          .format(min_params["c1"], min_params["c2"], min_params["c3"]))

    plt.show()
