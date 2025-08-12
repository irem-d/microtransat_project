using System;
using System.IO;
using System.Text.Json;

class Program
{
    static void Main(string[] args)
    {
        var logDir = Path.Combine("..", "logs");
        if (!Directory.Exists(logDir))
        {
            Console.WriteLine("Logs folder not found. Run Python simulation first.");
            return;
        }
        var files = Directory.GetFiles(logDir, "run_*.json");
        if (files.Length == 0)
        {
            Console.WriteLine("No run_*.json files found in ../logs. Run Python simulation first.");
            return;
        }
        Array.Sort(files);
        var latest = files[^1];
        Console.WriteLine($"Reading log: {latest}");
        var text = File.ReadAllText(latest);
        var entries = JsonSerializer.Deserialize<dynamic[]>(text);
        var last = entries[^1];
        var fusion = last.GetProperty("fusion");
        var energy = last.GetProperty("energy");
        double soc = energy.GetProperty("soc").GetDouble();
        bool routeAlert = last.GetProperty("route_alert").GetBoolean();
        dynamic fusionObj = new { obstacle = fusion.GetProperty("obstacle").GetString(), severity = fusion.GetProperty("severity").GetString(), direction = fusion.GetProperty("direction").GetDouble() };
        var decision = Decision.EvaluateSituation(fusionObj, soc, routeAlert);
        Console.WriteLine($"Decision: {decision.action} because {decision.reason}");
        var motors = MotorControl.SendMotorCommand(decision.action);
        Console.WriteLine($"Motor PWM -> left:{motors.left} right:{motors.right}");
    }
}
