import json
from collections import Counter, defaultdict


class Subscription:
    def __init__(self, subscription_id: str, user_name: str, plan_name: str,
                 status: str, start_date: str, end_date: str, monthly_cost: float):
        self.__subscription_id = subscription_id
        self.user_name = user_name
        self.plan_name = plan_name
        self.status = status
        self.start_date = start_date
        self.end_date = end_date
        self.monthly_cost = monthly_cost

    def get_subscription_id(self) -> str:
        return self.__subscription_id

class SubscriptionAnalyzer:
    def __init__(self, filepath: str):
        self.subscriptions = self._load_data(filepath)

    def _load_data(self, filepath: str) -> list[Subscription]:
        with open(filepath, "r", encoding="utf-8") as file:
            raw_data = json.load(file)
        return [Subscription(**item) for item in raw_data]

    def count_by_status(self) -> dict[str, int]:
        counts = Counter(sub.status for sub in self.subscriptions)
        return {
            "Active": counts.get("Active", 0),
            "Canceled": counts.get("Canceled", 0),
            "Expired": counts.get("Expired", 0)
        }

    def top_mrr_plan(self) -> dict[str, str | float]:
        mrr_by_plan = defaultdict(float)
        for sub in self.subscriptions:
            if sub.status == "Active":
                mrr_by_plan[sub.plan_name] += sub.monthly_cost

        best_plan, max_mrr = max(mrr_by_plan.items(), key=lambda item: item[1])
        return {
            "plan_name": best_plan,
            "mrr": round(max_mrr, 2)
        }

    def top_canceled_user(self) -> dict[str, str | int]:
        canceled_counts = Counter(
            sub.user_name for sub in self.subscriptions if sub.status == "Canceled"
        )
        top_user, count = canceled_counts.most_common(1)[0]
        return {
            "user_name": top_user,
            "canceled_count": count
        }

    def average_cost_by_plan(self) -> dict[str, float]:
        costs_by_plan = defaultdict(list)
        for sub in self.subscriptions:
            costs_by_plan[sub.plan_name].append(sub.monthly_cost)

        return {
            plan: round(sum(costs) / len(costs), 2)
            for plan, costs in costs_by_plan.items()
        }

    def save_results(self, output_path: str) -> None:
        result = {
            "status_counts": self.count_by_status(),
            "highest_mrr_plan": self.top_mrr_plan(),
            "most_canceled_user": self.top_canceled_user(),
            "average_plan_cost": self.average_cost_by_plan()
        }
        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(result, file, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    analyzer = SubscriptionAnalyzer("V_6_data.json")
    analyzer.save_results("result.json")
