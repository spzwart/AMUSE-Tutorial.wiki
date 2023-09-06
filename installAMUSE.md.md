# Installing AMUSE
## Why even install AMUSE?
AMUSE encapsulates over 50 codes and allows you to combine many of them to simulate scenarios that could easily take years of custom integration were you to combine the codes by hand. Compiling all 50 packages combined in AMUSE separately would take a considerable effort, so AMUSE definitely improves on the user experience (not to speak about the joy of interacting directly with fortran code!). Still, choosing the right path to installing AMUSE can save you a headache. This guide is tailored towards Leiden observatory graduate students, so maybe not *all* codes will compile, but enough will compile to get your started on a trajectory of computational astrophysics. Below I will briefly outline my installation recommendations for your own laptop and a common usage scenario of using the university workstations or local clusters like ALICE. Read briefly the outline of the use cases and the recommended installation instructions and then proceed to the corresponding section.

## Choosing a path of least resistance.
### Leiden Observatory student/staff
You might be taking the course "Simulation and Modeling in Astrophysics", this means you are a student at the Leiden observatory, and IT will have provided you with an install of AMUSE. You can use the Leiden workstations (pczaalXX, studentXX, or any "staff" workstation with the name of a Dutch lake, with permission of the user!), the [virtual desktop](https://helpdesk.strw.leidenuniv.nl/wiki/doku.php?id=manuals:virtualdesktopserver) or the [ALICE tier 2 cluster](https://wiki.alice.universiteitleiden.nl/index.php?title=Getting_an_account). Please go [here](https://github.com/spzwart/AMUSE-Tutorial/wiki/installAMUSE.md/_edit#using-amuse-on-leiden-observatory-systems-without-installing)
### MacOS (arm64/Intel)
Being the owner of a Macbook you can successfully use a portion of the AMUSE pacakges. The best user experience is using the conda package manager, since it can install the compilers such as clang, gfortran and other dependencies in the environment. Please proceed to the instructions [here (to be uploaded))]

More to follow
### Windows
In this case I recommend to use the windows subsystem for Linux to install AMUSE in.

More to follow

### Linux
You can just follow the instructions for installing your dependencies and then install everything via pip / compile from scratch.

More to follow


## On conda and virtual environments:
First of all, let me advice you to always use virtual environments. It costs you only one command every time you open the terminal to activate the right environment, but breaking your installation (without any noticeable errors!) because you are doing 2-3-4-...-N projects with your one golden Python install is just bad practice and easy to avoid! 

### Conda
Conda is an excellent tool when you work on your local system, especially since it provides a graphical user interface for their package manger for novice users. Please actually make sure you make a new environment for this course though! Conda however is less than ideal however on institute workstations and high performance compute, this is because it will bring all its own binaries (eating up your valuable home disk space unless configured correctly) and it will not use any of the excellent packages the IT already installed for you (probably with a better idea of which optimizations and versions you need!) 

On non unix operating systems (macOS and Windows) primarily, it is a really good tool and I would advice you to use it.
[A tutorial on using conda](https://conda.io/projects/conda/en/latest/user-guide/getting-started.html)

### Virtualenv
Virtual environment are the Python native solution to managing many different environments. One of the primary benefits on observatory systems is that you can load a good version of Python on your observatory system with the command `module load Python`. This will load the default version of Python for your system that the IT already installed. This ensure you always know what version of Python you are using (check: `module list`). After doing so, you can create a virtual environment in your project directory with the following command:
```bash
python -m venv name_of_this_virtual_environment
```
After creating this a `name_of_this_virtual_environment` directory is created with a virtual environment in it, how convenient! Now activate it:
```bash
source name_of_this_virtual_environment/bin/activate
```
The primary benefit of this is that now your virtual environment is in the same directory as your project (if you ran the command in the right spot). Now you can continue to install things, don't forget to load Python and the virtual environment on every reopening of your terminal!
+
## Installation AMUSE with the right dependencies
This is preferable if you have a personal system that you want to use AMUSE on. Pip installation is great for linux as many wheels are built for this target, in the case of MacOS and other platforms you will need to compile from source.
### Notes on installation from pypi
Sometimes the installer of the default `amuse` package will fail to install some packages and not install everything, in this case you can always install AMUSE by just installing each package you need:
```
pip install amuse-framework
pip install amuse-$(community_code_name)
```
### Notes on compilation from the source 
You will only succesfully install packages you have the right dependencies for, make sure you have gcc, fortran, nvidia installed correctly before attempting this. At the end, verify that the codes that you need are in the succesfully installed list. If not they are not, check out the error for the specific code. 

In order to install from the source you first need to clone amuse from github:
```
git clone https://github.com/amusecode/amuse.git
```
After that you need to go into the directory, pip install the package and run the develop_build (which actually tries to compile all packages!):
```
cd amuse
pip install -r requirements.txt
pip install -e .
python setup.py develop_build
```
## Using AMUSE on Leiden Observatory systems without installing
At the Leiden observatory, most scientific software is available via the `module` system. To see which software you can access on the pc, use the following command:
```bash
module available
```
During this course you will need the most recent version of AMUSE, so please find the module `AMUSE/2023.5.1` in the list. We will try to load this module with the load command:
```bash
module load AMUSE/2023.5.1
```
Now, we need to check it actually did something, by checking what is loaded with:
```bash
module list
```
You will now probably see a whole bunch of packages show up! On my system I get:
```bash
﻿→ module list

Currently Loaded Modules:
  1) Miniconda3/4.9.2               6) numactl/2.0.14-GCCcore-11.3.0     11) OpenSSL/1.1                      16) UCC/1.0.0-GCCcore-11.3.0    21) ScaLAPACK/2.2.0-gompi-2022a-fb
  2) GCCcore/11.3.0                 7) XZ/5.2.5-GCCcore-11.3.0           12) libevent/2.1.12-GCCcore-11.3.0   17) OpenMPI/4.1.4-GCC-11.3.0    22) AMUSE/2023.5.1
  3) zlib/1.2.12-GCCcore-11.3.0     8) libxml2/2.9.13-GCCcore-11.3.0     13) UCX/1.12.1-GCCcore-11.3.0        18) gompi/2022a
  4) binutils/2.38-GCCcore-11.3.0   9) libpciaccess/0.16-GCCcore-11.3.0  14) libfabric/1.15.1-GCCcore-11.3.0  19) OpenBLAS/0.3.20-GCC-11.3.0
  5) GCC/11.3.0                    10) hwloc/2.7.1-GCCcore-11.3.0        15) PMIx/4.1.2-GCCcore-11.3.0        20) FlexiBLAS/3.2.0-GCC-11.
```
This shows that all the dependencies of AMUSE have been loaded correctly. AMUSE requires several pieces of software to work correctly, and this is an efficient way of the observatory IT of making sure we have the correct of everything!

Now we need to make sure that we actually use the correct python (the one that has AMUSE installed!). You can do so using the which command:
```bash
→ which python
/easybuild/easybuild/fc37/software/AMUSE/2023.5.1/bin/python
```
> [!NOTE]  
> When you create a virtual environment you need to make sure you can access the parent packages, you can do so by adding the --system-site-packages flag to your virtual environment:
> ```bash
> python -m venv --system-site-packages your_virtual_environment_with_amuse_from_module_installed
> ```

## Using Visual Studio Code to work remotely on observatory systems
Here I will briefly schedule a workflow that I personally use to effectively use the observatory systems. 
You will need to install the following things:
- [Visual studio code](https://code.visualstudio.com/)
- [Add your ssh key to the observatory system](https://helpdesk.strw.leidenuniv.nl/wiki/doku.php?id=services:2fa:sshkeys) (only for macOS/linux)
- [Install the vscode ssh plugin](https://code.visualstudio.com/docs/remote/troubleshooting#_installing-a-supported-ssh-client)
Then you can follow [these instructions](https://code.visualstudio.com/docs/remote/ssh-tutorial) to login to your pczaal.ssh.strw.leidenuniv.nl of choice! 




### Footnote
Please refer to [this page](https://amuse.readthedocs.io/en/latest/install/howto-install-AMUSE.html) for the complete installation instructions.