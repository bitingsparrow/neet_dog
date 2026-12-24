class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        gas_cost = []
        num_stns = len(gas)
        for i in range(num_stns):
            gas_cost.append([gas[i] - cost[i], i])

        gas_cost.sort(key=lambda x: x[0], reverse=True)

        # if all zeros exit true
        is_all_zeros = all(row[0] == 0 for row in gas_cost)
        if is_all_zeros:
            return 0

        # if all zeros or less than zeros exit false
        all_zeros_or_less_than_zeros = all(row[0] <= 0 for row in gas_cost)
        if all_zeros_or_less_than_zeros:
            return -1

        gas_cost = list(filter(lambda x: x[0] > 0, gas_cost))

        for gas_cost_idx in range(len(gas_cost)):
            idx = gas_cost[gas_cost_idx][1]
            circuit_exists_1 = True
            circuit_exists_2 = True
            tank = 0
            for j in range(idx, num_stns):
                tank += (gas[j] - cost[j])
                if tank < 0:
                    circuit_exists_1 = False
                    break
            if not circuit_exists_1:
                continue

            for k in range(0, idx):
                tank += (gas[k] - cost[k])
                if tank < 0:
                    circuit_exists_2 = False
                    break
            if not circuit_exists_2:
                continue

            return idx # circuit_exists_1 and circuit_exists_2

        return -1
