# 1. Define a global variable and initialize it to 0.
call_count = 0


# 2. Create the function track_calls()
def track_calls():
    # We use the 'global' keyword to tell Python we want to modify 
    # the variable defined outside this function, not create a new local one.
    global call_count

    # Increment the global variable
    call_count += 1

    # Print the current count
    print(f"Function called {call_count} times.")


# 3. Call track_calls() several times to see it work
track_calls()
track_calls()
track_calls()