# Planned methodology

1. Extract TOA radiances and verify units, flags, and calibration versions.
2. Select a common projected grid, document CRS and resampling, and preserve coverage information.
3. Screen clouds, invalid pixels, viewing geometry and temporal differences.
4. Evaluate spectral response differences before pairing bands. Do not assume nominal wavelengths are interchangeable.
5. Compute metrics per band using positive, finite reference radiances. Bias is target minus reference; rRMSE is RMSE divided by mean reference radiance. R2 is 1 minus SSE/SST, not squared correlation.

The repository currently implements only step 5 on already matched arrays. The configuration is illustrative.
