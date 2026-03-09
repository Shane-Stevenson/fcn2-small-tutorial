import cfgrib
import matplotlib.pyplot as plt
import numpy as np
import xarray as xr
import cartopy.crs as ccrs
import cartopy.feature as cfeature

# Path to your GRIB file
grib_file = "fourcastnetv2-small.grib"

# Load the GRIB file using xarray
ds = xr.open_dataset(grib_file, engine='cfgrib')

# Display the dataset structure
print(ds)

# Check the shape of a specific variable (e.g., "t2m" for 2-meter temperature)
for var in ds.data_vars:
    print(f"Shape of '{var}': {ds[var].shape}")

def robinson_predictions_plot(predictions, variable, t, huh=False):
    dat = predictions[variable].values[t]
    if huh:
        dat = predictions[variable].values[t][0]
    print(dat.shape)
    
    # Create subplots with the Robinson projection centered on the Pacific (central_longitude=180)
    central_longitude = 180
    projection = ccrs.Robinson(central_longitude=central_longitude)
    
    fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(15, 5), subplot_kw={'projection': projection})
    
    # Define the extent of the map (in degrees)
    extent = (-180, 180, -90, 90)
    
    # Define the color limits
    vmin, vmax = -2, 1
    
    
    # Plot the prediction data
    ax.set_global()
    im1 = ax.imshow(np.roll(dat, shift=dat.shape[-1]//2, axis=-1), 
                       transform=ccrs.PlateCarree(central_longitude=0), 
                       cmap="jet", extent=extent, origin='upper')
    ax.coastlines()
    # ax[0].add_feature(cfeature.BORDERS)
    ax.set_title(f"FourCastNetv2 prediction - {variable} - Dec 25, 2024 - {t * 6} hours from initialization")
    
    
    # Add colorbar
    fig.colorbar(im1, ax=ax, orientation='horizontal', fraction=0.046, pad=0.08)
    
    for i in np.arange(2):
        gl = ax.gridlines(draw_labels=True, dms=True, x_inline=False, y_inline=False)
        gl.top_labels = False
        gl.right_labels = False

    plt.savefig(f'FourCastNetv2 prediction - {variable} - Dec 25, 2024 - {t * 6} hours from initialization.png')
    fig.tight_layout()
    plt.show()
    
robinson_predictions_plot(ds, 'u10', 4)
robinson_predictions_plot(ds, 'msl', 4)
robinson_predictions_plot(ds, 'sp', 4)
robinson_predictions_plot(ds, 't', 4, True)
