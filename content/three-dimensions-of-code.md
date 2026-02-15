Title: The three dimensions of code
Date: 2026-02-15 11:06
Modified: 2026-02-15 11:06
Category: OpenSCAD, 3D-Printing
Tags: openscad, 3dprinting
Slug: three-dimensions-of-code
Authors: Bennet Schubert
Summary: Setup and Usage of OpenSCAD for 3d printing
Status: published

Over the years I have been working with a lot of different software suites and tools to get my 3d modeling and cad design done.
Some of the the solutions were better than others.  Most of the are pretty similar.

One of the tools has always been somewhat different. Still as a programmer, who loves coding and is used to working within a text editor, there is a lovable tool out there.
It is called [OpenSCAD](https://openscad.org/).

Benefits of using OpenSCAD:

- versioning using git
- works in your vim

## OpenSCAD

### Installation

While writing this article I am working on a windows machine.
So here is what I did to get started on windows:

1. Open Powershell (Win + R, type "powershell", hit enter) 
2. Paste the command from the [downloads page](https://openscad.org/downloads.html#windows) `winget install --id=OpenSCAD.OpenSCAD -e`
3. Confirm windows warning about system changes

After that you can find a link to the OpenSCAD gui in your windows start menu.

4. Follow the instuctions at the [OpenSCAD User Manual](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Using_an_external_Editor_with_OpenSCAD) on how to use an real text editor (vim)

Thats all. Now you can start playing around with OpenSCAD.

Also not that there is vim-lsp plugin for openscad. I installed it using the command `LspInstall openscad_lsp` within my LazyVim setup

### Usage

I will not repeat what other, better people have been explaining much more precise than I ever could. Instead here are a few references that I liked:

- [How to create a hinge step by step](https://learn.cadhub.xyz/docs/definitive-beginners/your-openscad-journey)
- [OpenSCAD Cheatsheet](https://openscad.org/cheatsheet/)
- [Modules for Sector / Arc](https://openhome.cc/eGossip/OpenSCAD/SectorArc.html)
- [Wikipedia Article about 2€ Coin](https://en.wikipedia.org/wiki/2_euro_coin)
- [Variables not Accumulating on Stackoverflow](https://stackoverflow.com/questions/68960320/openscad-variable-not-accumulating)

So here is what I came up with after 3 or 4 hours of work. I guess in freecad it would have take me almost the same time.

~~~openscad


{!modular_cutting_board_stand.scad!}


~~~

Which when rendered looks like this.

![OpenSCAD Render of modular cutting board stand]({attach}/modular_cutting_board_stand.png)

## Printing the model

__TODO__: Document which settings were used for printing, what went wrong, what went well? Also add a photo of the finished print in equipped with cutting boards.

## What I have learned

Always add a reference object to your scene before printing. It helps a lot in visualizing dimensions and picking sensible values.
In my example I have used a 2€ coin as a reference.

For loops in OpenSCAD are a litte bit funny. Accumulating a feels pretty strange to me. Also I should have read the documentation on variables.

## Ideas

- OpenSCAD library for reference objects: coins, lighters, matches, ...
- Investigate how all the global variables can be avoided and make a library module out of my rails
