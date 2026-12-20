# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.16.7
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Your first spectrum
#
# Open a processed proton spectrum, zoom in on a peak, then save your work. You do not need to process a FID for this first example.
#
# If you have not installed the NMR plugin yet, follow [Install the NMR plugin](installation.rst). That page also explains how to open a notebook. Paste each code cell into your notebook and press **Shift+Enter**, from top to bottom.
#
# ## Display the example
#
# The example data are public and are downloaded when needed on the first read. Keep an internet connection for that first run. The quoted path identifies this example; you can use it unchanged.
#

# %%
import spectrochempy as scp

spectrum = scp.nmr.read("nmrdata/bruker/tests/nmr/topspin_1d", expno=1, procno=1)
_ = spectrum.real.plot(xlim=(-2.0, 12.0))


# %% [markdown]
# You should see narrow proton resonances on a chemical-shift axis in ppm. `spectrum` is the name we give the loaded data. `.real.plot()` displays the real part of the spectrum. `_ =` keeps the figure visible without printing the plotting object's description.
#
# ## Zoom in
#
# Change `xlim` to display a smaller range. It changes the view, not the data. Here we inspect the main resonance between -0.5 and 2 ppm.
#

# %%
_ = spectrum.real.plot(xlim=(-0.5, 2.0))


# %% [markdown]
# ## Save a figure and the spectrum
#
# Run these two lines in your notebook to write a PNG figure and a SpectroChemPy `.scp` file in your current notebook folder. Choose another name to keep an earlier result. The `.scp` file retains the data and metadata, so you can reopen it later.
#

# %% tags=["skip-execution"]
_ = spectrum.real.plot(xlim=(-0.5, 2.0), output="my-spectrum.png")
_ = spectrum.write("my-spectrum.scp")


# %% [markdown]
# To reopen your saved file in a later session, run:
#

# %% tags=["skip-execution"]
import spectrochempy as scp  # noqa: E402

spectrum = scp.nmr.read("my-spectrum.scp")
_ = spectrum.real.plot()


# %% [markdown]
# ## Use your own data
#
# In the first cell, replace the quoted folder path by the folder containing your Bruker experiment numbers, then change `expno` and `procno` to choose an experiment and its processed spectrum. For example, a Windows path can be written as `"C:/Users/YourName/NMR/sample"`.
#
# For JEOL, Agilent or a recorded signal, follow [Open your NMR data](../userguide/reading_data.ipynb). To transform a FID into a spectrum, continue with [the 1D processing recipe](../userguide/processing_1d.ipynb).
#
# Data: Christian Fernandez, LCS, distributed through spectrochempy_data under CC BY 4.0.
#
