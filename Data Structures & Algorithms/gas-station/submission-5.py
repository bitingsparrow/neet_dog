class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        gas_cost = []
        num_stns = len(gas)
        for i in range(num_stns):
            gas_cost.append([gas[i] - cost[i], i])

        positives, negatives, zeros = [], [], []
        for gc in gas_cost:
            if gc[0] > 0:
                positives.append(gc)
            elif gc[0] < 0:
                negatives.append(gc)
            else:
                zeros.append(gc)

        # if all zeros exit true
        if len(zeros) == num_stns:
            return 0

        # if all zeros or less than zeros exit false
        if len(zeros) + len(negatives) == num_stns:
            return -1

        positives.sort(key=lambda x: x[0], reverse=True)
        gas_cost = positives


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
