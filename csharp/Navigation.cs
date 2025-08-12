using System;

public static class Navigation
{
    public static double CheckRouteDeviation(double currentLat, double currentLon, double plannedLat, double plannedLon)
    {
        double dlatKm = (currentLat - plannedLat) * 111.0;
        double dlonKm = (currentLon - plannedLon) * 111.0;
        double dist = Math.Sqrt(dlatKm*dlatKm + dlonKm*dlonKm);
        return dist;
    }
}
