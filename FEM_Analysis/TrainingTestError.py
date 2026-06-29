import numpy as np
import matplotlib.pyplot as plt
import json
import time

from AnalyticalSolutionDisplacement_v4 import analytical_model
import EPFLcolors


def flatten(xss):
    return [x for xs in xss for x in xs]


def compute(data):
    plots = False
    save_plots = False
    nlgeom = True

    # Discretization
    disc_t = 0.1
    disc_r = 0.1

    # Inputs
    E = 0.4485
    nu = 0.47

    if data == "Training":
        config = [{"R": 3, "d": 1.5, "r": 1, "l": 220, "curl": [0.00000000e+00,
                                                                -2.27610266e-02,
                                                                2.88504193e-01,
                                                                6.87519943e-01,
                                                                1.32824511e+00,
                                                                2.51903789e+00,
                                                                4.17917946e+00,
                                                                7.15888112e+00,
                                                                1.25058338e+01,
                                                                2.08138212e+01,
                                                                3.53436402e+01,
                                                                6.37370151e+01]},
                  {"R": 3.5, "d": 1.5, "r": 1, "l": 173, "curl": [0.00000000e+00,
                                                                  -1.60986402e-01,
                                                                  -8.84284856e-02,
                                                                  2.88630207e-01,
                                                                  6.63670214e-01,
                                                                  1.02159714e+00,
                                                                  1.70731583e+00,
                                                                  2.66222806e+00,
                                                                  4.12025021e+00,
                                                                  5.97115605e+00,
                                                                  8.51240039e+00,
                                                                  1.21439367e+01,
                                                                  1.65385633e+01,
                                                                  2.33999040e+01,
                                                                  3.01196154e+01,
                                                                  3.92904575e+01,
                                                                  4.84242637e+01,
                                                                  6.23201605e+01,
                                                                  8.57303324e+01,
                                                                  1.06011763e+02,
                                                                  1.23923298e+02,
                                                                  1.46886176e+02]},
                  {"R": 4, "d": 1.75, "r": 1, "l": 172, "curl": [0.00000000e+00,
                                                                 -7.24754130e-03,
                                                                 3.54135754e-01,
                                                                 3.34523304e-01,
                                                                 2.85535314e-01,
                                                                 2.89698721e-01,
                                                                 7.26587747e-01,
                                                                 1.32625439e+00,
                                                                 1.76672449e+00,
                                                                 2.57655185e+00,
                                                                 3.70335789e+00,
                                                                 5.46243106e+00,
                                                                 7.91279565e+00,
                                                                 1.09433203e+01,
                                                                 1.55270349e+01,
                                                                 2.09382699e+01,
                                                                 2.75299437e+01,
                                                                 3.64463134e+01,
                                                                 4.54664729e+01,
                                                                 6.81300002e+01,
                                                                 9.43350365e+01,
                                                                 1.21038009e+02,
                                                                 1.44071132e+02,
                                                                 1.69743511e+02]}
                  ]

    else:
        config = [{"R": 3, "d": 1.25, "r": 1, "l": 182, "curl": [0.0,
                                                                 0.27275624191841885,
                                                                 0.28210836831740127,
                                                                 0.4072737219373965,
                                                                 0.9608963705653462,
                                                                 1.9165449758333706,
                                                                 2.355822835095374,
                                                                 3.508074352191205,
                                                                 4.933643209378144,
                                                                 7.087363864218619,
                                                                 10.030953130711042,
                                                                 13.662731265898875,
                                                                 19.325794829405638,
                                                                 24.684789466961718,
                                                                 30.713770676435814,
                                                                 37.7205625693539,
                                                                 50.013335564065855,
                                                                 71.95591347288882,
                                                                 106.64258655645932,
                                                                 127.26352624126976,
                                                                 164.50198333392657,
                                                                 360,
                                                                 450,
                                                                 540,
                                                                 720,
                                                                 ]},
                  {"R": 3.5, "d": 1.75, "r": 1, "l": 187, "curl": [0.0,
                                                                   0.32163418208872163,
                                                                   0.399350580119451,
                                                                   0.43120792643587125,
                                                                   0.8894355789914488,
                                                                   0.9632570592679635,
                                                                   1.4930566786857136,
                                                                   2.391366386681101,
                                                                   3.6693544159176605,
                                                                   5.081306332734394,
                                                                   6.801367364863582,
                                                                   9.467400785295867,
                                                                   13.315338781166542,
                                                                   17.413171715175082,
                                                                   22.64448245936825,
                                                                   29.072255732704043,
                                                                   36.96686879350464,
                                                                   44.663320331098525,
                                                                   59.632778163001085,
                                                                   83.1042965404457,
                                                                   114.02351943167857,
                                                                   134.61804038444768,
                                                                   159.73336533258475,
                                                                   400,
                                                                   510,
                                                                   ]}
                  ]

    with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\Optimization_Log_v4.json", 'r') as f:
        load_dict = json.load(f)
        particles_time_array = np.array(load_dict["particles"])
        errors_time_array = np.array(load_dict["errors"])
        particle = particles_time_array[np.where(errors_time_array == np.min(errors_time_array))][0]

    curl_results_time = []
    duration = 0.0

    for epoch in range(particles_time_array.shape[0] - 1):
        particles = particles_time_array[epoch, :, :]
        errors = errors_time_array[epoch, :]
        particle = particles[np.where(errors == np.min(errors))][0]
        curl_results = []
        print("\n\nEpoch: {0:d}".format(epoch + 1))

        for conf in config:
            curl_design = []
            for k in range(len(conf["curl"])):
                start_time = time.time()
                model_curl = analytical_model(R=conf["R"],
                                              d=conf["d"],
                                              r=conf["r"],
                                              l=conf["l"],
                                              p_i=0.007 * (k + 1),
                                              p_o=0.0,
                                              disc_t=disc_t,
                                              disc_r=disc_r,
                                              E=E,
                                              nu=nu,
                                              c1=particle[0],
                                              c2=particle[1],
                                              c3=particle[2],
                                              c4=particle[3],
                                              c5=particle[4],
                                              c6=particle[5],
                                              plots=False,
                                              save_plots=False,
                                              nlgeom=True)
                start_time = time.time() - start_time
                duration += start_time

                curl_design.append(abs(model_curl - conf["curl"][k]))
                print("Pressure {0:d}/{1:d} evaluated".format(k + 1, len(conf["curl"])))

            curl_results.append(curl_design)
        curl_results_time.append(curl_results)

    return curl_results_time


if __name__ == "__main__":

    curl_results_time1 = compute("Training")
    curl_results_time2 = compute("Test")

    fig, axs = plt.subplots(nrows=1, ncols=1)

    # Compute Error
    errors1 = []
    errors2 = []
    errors1_weighted = []
    errors2_weighted = []
    epochs = np.arange(len(curl_results_time1))
    for epoch in epochs:
        flat_error = flatten(curl_results_time1[epoch])
        errors1.append(sum(flat_error)/len(flat_error))
        flat_error = flatten(curl_results_time2[epoch])
        errors2.append(sum(flat_error) / len(flat_error))

        run_error = []
        weight1 = 0.0
        for conf in range(len(curl_results_time1[epoch])):
            for i in range(len(curl_results_time1[epoch][conf])):
                curl_result_weighted = np.power(curl_results_time1[epoch][conf][i], 2) * (i + 1)
                run_error.append(curl_result_weighted)
                weight1 += (i+1)
        errors1_weighted.append(np.power(sum(run_error) / weight1, 0.5))

        run_error = []
        weight2 = 0.0
        for conf in range(len(curl_results_time2[epoch])):
            for i in range(len(curl_results_time2[epoch][conf])):
                curl_result_weighted = np.power(curl_results_time2[epoch][conf][i], 2) * (i + 1)
                run_error.append(curl_result_weighted)
                weight2 += (i + 1)
        errors2_weighted.append(np.power(sum(run_error) / weight2, 0.5))

    axs.plot(epochs, errors1, color=EPFLcolors.colors[0])
    axs.plot(epochs, errors2, color=EPFLcolors.colors[2])

    axs.plot(epochs, errors1_weighted, color=EPFLcolors.colors[0])
    axs.plot(epochs, errors2_weighted, color=EPFLcolors.colors[2])

    axs.set_xlabel("Epoch")
    axs.set_ylabel("Average error [°]")
    axs.legend(["Training", "Test", "Training RMSE Weighted", "Test RMSE Weighted"],
               bbox_to_anchor=(0.05, 0.95), loc='upper right')

    import tikzplotlib
    tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\TrainingTestError.tex")
    plt.show()

    print("Training Error: {0:.2f}°".format(errors1[-1]))
    print("Test Error: {0:.2f}°".format(errors2[-1]))
    print("Training Weighted RSME Error: {0:.2f}°".format(errors1_weighted[-1]))
    print("Training Weighted RSME Error: {0:.2f}°".format(errors2_weighted[-1]))
