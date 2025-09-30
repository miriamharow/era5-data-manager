import cdsapi

def download():
    c = cdsapi.Client()
    c.retrieve(
        'reanalysis-era5-single-levels',
        {
            'product_type': 'reanalysis',
            'variable': [
                '2m_temperature', '2m_dewpoint_temperature',
                'surface_pressure', 'mean_sea_level_pressure',
                '10m_u_component_of_wind', '10m_v_component_of_wind',
                'total_precipitation',
            ],
            'date': '2024-07-15',
            'time': [f"{h:02d}:00" for h in range(24)],
            'area': [32.2, 34.7, 31.2, 35.7],  # box around Jerusalem
            'format': 'netcdf',
        },
        'era5_20240715_jerusalem.nc'
    )

if __name__ == "__main__":
    download()
