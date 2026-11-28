class Display:

    @staticmethod
    def show_results(results):

        print("\n")
        print("=" * 65)
        print("                  HASH CRAFT RESULTS")
        print("=" * 65)

        for algorithm, value in results.items():

            print(f"\n[{algorithm}]")

            if isinstance(value, dict):
                print("Hash       :", value["hash"])
                print("Salt       :", value["salt"])

            else:
                print("Hash       :", value)

        print("\n" + "=" * 65)