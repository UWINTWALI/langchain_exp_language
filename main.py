from chain import run_chain

def main():
    activity = "play Guitar"  # Change this freely
    print("\n LCEL  Runner \n")
    
    final_plan = run_chain(activity, debug=True)

    print("\n  Final Output:")
    print(final_plan)

if __name__ == "__main__":
    main()
