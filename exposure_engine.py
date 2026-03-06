def compute_exposure(route_points, aqi_values):

    exposure = 0

    for aqi in aqi_values:
        exposure += aqi

    return exposure / len(aqi_values)