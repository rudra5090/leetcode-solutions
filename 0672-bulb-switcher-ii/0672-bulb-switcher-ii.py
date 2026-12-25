class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        n = min(n, 6)

        initial = (1,) * n

        states = {initial}

        for _ in range(presses):

            new_states = set()

            for state in states:

                # Button 1: Flip all bulbs
                new_states.add(tuple(1 - x for x in state))

                # Button 2: Flip even positions
                new_states.add(tuple(
                    1 - x if (i + 1) % 2 == 0 else x
                    for i, x in enumerate(state)
                ))

                # Button 3: Flip odd positions
                new_states.add(tuple(
                    1 - x if (i + 1) % 2 == 1 else x
                    for i, x in enumerate(state)
                ))

                # Button 4: Flip positions 1, 4, 7...
                new_states.add(tuple(
                    1 - x if i % 3 == 0 else x
                    for i, x in enumerate(state)
                ))

            states = new_states

        return len(states)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna