public static class MotorControl
{
    public static (int left, int right) SendMotorCommand(string action)
    {
        int baseLeft = 1400;
        int baseRight = 1400;
        return action switch
        {
            "change_course" => (1300,1500),
            "slow_and_reorient" => (1200,1200),
            "enter_power_saving" => (1100,1100),
            "correct_route" => (1500,1400),
            _ => (baseLeft, baseRight)
        };
    }
}
