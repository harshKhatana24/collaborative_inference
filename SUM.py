import main



def SUM():
    W = 500
    F = 300

    print("SUM")

    # total candidate offloaders
    N_x = int(
        input("enter no. of potential offloaders: ")
    )

    # remaining candidate set
    N_X = list(range(1, N_x + 1))
    # selected offloader set
    N_X_0 = []

    # total utility
    U_X_SUM = 0

    while len(N_X) > 0:

        best_density = float('-inf')
        i_star = -1
        selected_utility = 0

        #trying every one
        for i in N_X:

            # line 4
            U_X_i, Wi_list, Fi_list = main.SRA(i,W,F)
            total_w = sum(Wi_list)
            total_f = sum(Fi_list)

            # avoid division by zero
            if total_w + total_f == 0:
                continue

            # line 5
            density = (U_X_i/(total_w + total_f))

            print("i =",i,"density =",density)

            # argmax
            if density > best_density:
                best_density = density
                i_star = i
                selected_utility = U_X_i
                selected_w = total_w
                selected_f = total_f

        if i_star == -1: #no feasible user
            break


        N_X_0.append(i_star)#add selected user
        N_X.remove(i_star) #remove selected user
        U_X_SUM += selected_utility


        W -= selected_w
        F -= selected_f

        print()

        print("selected i* =", i_star)
        print("remaining W =", W)
        print("remaining F =", F)

        print()

        # resource exhaustion
        if W <= 0 or F <= 0:
            break

    print()
    print("N_X_0 =", N_X_0)
    print("U_X_SUM =", U_X_SUM)


if __name__ == '__main__':
    SUM()