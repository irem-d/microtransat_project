using System;

public class DecisionResult
{
    public string action;
    public string reason;
}

public static class Decision
{
    public static DecisionResult EvaluateSituation(dynamic fusion, double soc, bool routeAlert)
    {
        if (fusion.obstacle != "none")
        {
            if (fusion.severity == "high") return new DecisionResult{ action="change_course", reason="high_obstacle" };
            return new DecisionResult{ action="slow_and_reorient", reason="obstacle_detected" };
        }
        if (soc < 0.20) return new DecisionResult{ action="enter_power_saving", reason="low_battery" };
        if (routeAlert) return new DecisionResult{ action="correct_route", reason="deviation" };
        return new DecisionResult{ action="maintain_course", reason="all_clear" };
    }
}
