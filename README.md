<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/openplan-labs/branding/main/assets/logo/mark-dark.svg">
  <img src="https://raw.githubusercontent.com/openplan-labs/branding/main/assets/logo/mark-accent.svg" width="44" alt="OpenPlan Labs">
</picture>

# Awesome PDDL [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of PDDL (Planning Domain Definition Language) resources — planners, parsers, editors, domain collections, and learning material.

PDDL is the standard modelling language of automated planning, used by the
International Planning Competitions since 1998. This list covers the language
itself and the tooling around it. Browse it as a filterable directory at
[openplan-labs.github.io/awesome-pddl](https://openplan-labs.github.io/awesome-pddl/).

## Contents

- [Getting Started](#getting-started)
- [Specifications](#specifications)
- [Editors](#editors)
- [Parsers and Libraries](#parsers-and-libraries)
- [Planners](#planners)
- [Validation and Tools](#validation-and-tools)
- [Domain Collections](#domain-collections)
- [Competitions](#competitions)
- [Courses, Books and Papers](#courses-books-and-papers)
- [Community](#community)

## Getting Started

- [AI Planning MOOC](https://open.ed.ac.uk/artificial-intelligence-planning/) - Open course materials from the University of Edinburgh's Artificial Intelligence Planning course by Tate and Wickler.
- [AI Planning Open Online Course](https://www.aiai.ed.ac.uk/project/plan/ooc/) - Edinburgh AIAI mirror of the AI Planning MOOC videos, slides, and assignments.
- [LearnPDDL](https://fareskalaboud.github.io/LearnPDDL/) - Short beginner's guide to writing your first domain and problem files, by Fares Kalaboud.
- [Modeling in PDDL](https://github.com/AI-Planning/modeling-in-pddl) - Course material for learning PDDL modelling, from the AI-Planning organization.
- [PDDL Education](http://education.planning.domains) - Educational resources hub of the planning.domains project.
- [Planning.wiki](https://planning.wiki) - Community wiki with PDDL guides and a full language reference, started by Adam Green.

## Specifications

- [HDDL](https://arxiv.org/abs/1911.05499) - Hierarchical extension of PDDL for HTN planning (Höller et al., 2020), the language of the IPC 2020 hierarchical track.
- [PDDL 1.2](https://homepages.inf.ed.ac.uk/mfourman/tools/propplan/pddl.pdf) - The original language manual by the AIPS-98 Planning Competition Committee (McDermott et al., 1998).
- [PDDL 2.1](https://jair.org/index.php/jair/article/view/10352) - Extension for temporal and numeric planning, with durative actions and plan metrics (Fox & Long, JAIR 2003).
- [PDDL 2.2](https://ipc08.icaps-conference.org/deterministic/data/edelkamp-hoffmann-ipcbooklet-2004.pdf) - Adds derived predicates and timed initial literals, the language of IPC-4 (Edelkamp & Hoffmann, 2004).
- [PDDL 3.0](http://cs-www.cs.yale.edu/homes/dvm/papers/pddl-ipc5.pdf) - Plan constraints and preferences, the language of IPC-5 (Gerevini & Long, 2005).
- [PDDL 3.1 BNF](http://pddl4j.imag.fr/repository/wiki/BNF-PDDL-3.1.pdf) - Complete corrected BNF definition of PDDL 3.1, prepared by Kovacs for IPC 2011.
- [PDDL Reference](https://planning.wiki/ref) - Version-by-version syntax reference on planning.wiki, covering PDDL 1.2 through PDDL+.
- [PDDL+](https://jair.org/index.php/jair/article/view/10471) - Mixed discrete-continuous planning with processes and events (Fox & Long, JAIR 2006).
- [PPDDL 1.0](https://web.archive.org/web/2020/http://reports-archive.adm.cs.cmu.edu/anon/2004/CMU-CS-04-167.pdf) - Probabilistic PDDL used in the IPC-4 and IPC-5 probabilistic tracks (Younes & Littman, 2004).
- [RDDL](https://users.cecs.anu.edu.au/~ssanner/IPPC_2011/RDDL.pdf) - Relational Dynamic Influence Diagram Language for factored probabilistic planning, used by the probabilistic IPCs since 2011 (Sanner, 2010).

## Editors

- [myPDDL](https://github.com/Pold87/myPDDL) - PDDL modelling toolkit for Sublime Text with snippets, syntax highlighting, and type-diagram generation.
- [PDDL mode for Emacs](https://www.emacswiki.org/emacs/PddlMode) - Emacs major mode with highlighting and templates for domains and problems.
- [pddl.vim](https://github.com/PontusHanssen/pddl.vim) - Vim syntax highlighting for PDDL files.
- [Planning.Domains Editor](https://editor.planning.domains) - Browser-based PDDL editor with plugins and cloud solver integration, no install required.
- [VS Code PDDL](https://marketplace.visualstudio.com/items?itemName=jan-dolejsi.pddl) - Language support, planner integration, and plan visualization for Visual Studio Code.

## Parsers and Libraries

### Python

- [lifted-pddl](https://github.com/AI-Planning/lifted-pddl) - Lightweight parser for lifted PDDL, without grounding.
- [pddl](https://github.com/AI-Planning/pddl) - Pure-Python parser and code generator for PDDL 3.1.
- [pddl-lib](https://github.com/hfoffani/pddl-lib) - PDDL library based on an ANTLR4 grammar, with Python bindings.
- [pddl-parser](https://github.com/pucrs-automated-planning/pddl-parser) - Simple classical-planning parser and planner in Python, from PUCRS.
- [PythonPDDL](https://github.com/openplan-labs/PythonPDDL) - Python PDDL parser and planner built on the Julia PDDL.jl interpreter.
- [Tarski](https://github.com/aig-upf/tarski) - Framework for specifying, modelling, and manipulating planning problems.
- [Unified Planning](https://github.com/aiplan4eu/unified-planning) - Common Python API for modelling problems and invoking many planning engines, from the AIPlan4EU project.

### Julia

- [PDDL.jl](https://github.com/JuliaPlanners/PDDL.jl) - Parser, interpreter, and compiler interface for PDDL in Julia. Planners not included.
- [SymbolicPlanners.jl](https://github.com/JuliaPlanners/SymbolicPlanners.jl) - Planners and heuristics built on the PDDL.jl interface.

### Java

- [PDDL4J](https://github.com/pellierd/pddl4j) - Library for PDDL parsing and planner development (Pellier & Fiorino).

### JavaScript

- [pddl-workspace](https://github.com/jan-dolejsi/pddl-workspace) - TypeScript PDDL parser and workspace model that powers the VS Code extension.

### Rust

- [pddl-rs](https://github.com/sunsided/pddl-rs) - PDDL 3.1 parser crate for Rust.

### C++

- [LAPKT](https://github.com/LAPKT-dev/LAPKT-public) - Lightweight Automated Planning ToolKit, C++ planning components with Python interfaces.

### Other

- [plasp](https://github.com/potassco/plasp) - PDDL-to-answer-set-programming translator from the Potassco group.

## Planners

### Classical

- [Fast Downward](https://www.fast-downward.org) - Heuristic-search planning system built on the SAS+ representation (Helmert, 2006); widely used as a research base. Includes the LAMA configuration as an alias.
- [FF](https://fai.cs.uni-saarland.de/hoffmann/ff.html) - Fast-Forward: enforced hill climbing on the relaxed-plan heuristic (Hoffmann & Nebel, 2001).
- [Powerlifted](https://github.com/abcorrea/powerlifted) - Lifted heuristic-search planner that avoids grounding entirely.
- [pyperplan](https://github.com/aibasel/pyperplan) - STRIPS planner in Python, aimed at teaching and prototyping. Not built for performance.
- [Scorpion](https://github.com/jendrikseipp/scorpion) - Fast Downward fork adding saturated cost partitioning over abstraction heuristics (Seipp & Helmert, 2018). Ships optimal and satisficing configurations.
- [SymK](https://github.com/speckdavid/symk) - Symbolic bidirectional search on BDDs, for cost-optimal and top-k planning (Speck, Mattmüller & Nebel, 2020). Based on Fast Downward.

### Temporal and Numeric

- [ENHSP](https://sites.google.com/view/enhsp/) - Expressive Numeric Heuristic Search Planner for numeric and PDDL+ problems.
- [LPG](https://lpg.unibs.it/lpg/) - Local-search planner for PDDL 2.2 domains with temporal and numeric features, from the University of Brescia.
- [Metric-FF](https://fai.cs.uni-saarland.de/hoffmann/metric-ff.html) - Numeric extension of FF handling PDDL 2.1 level-2 fluents.
- [OPTIC](https://planning.wiki/ref/planners/optic) - Temporal planner supporting preferences and time-dependent costs.
- [POPF](https://github.com/fmrico/popf) - Forwards-chaining temporal planner, maintained as a ROS 2 fork of the KCL original.
- [TFD](https://github.com/roveri-marco/TFD) - Mirror of Temporal Fast Downward for temporal-numeric planning.

### Hierarchical

- [GTPyhop](https://github.com/dananau/GTPyhop) - Goal-task-network planner in Python, successor of Pyhop.
- [PANDA](https://panda-planner-dev.github.io/) - HTN planning framework from Ulm University (Höller et al., 2021), including the PANDA-pi engine.
- [SHOP3](https://github.com/shop-planner/shop3) - Common Lisp HTN planner, successor of SHOP2 (Nau et al., 2003).

### Probabilistic and Nondeterministic

- [Paladinus](https://github.com/ramonpereira/paladinus) - Iterative depth-first search planner for fully observable nondeterministic (FOND) problems.
- [PROST](https://github.com/prost-planner/prost) - RDDL-based probabilistic planner using UCT-style trial-based heuristic tree search (Keller & Eyerich, 2012). Won the IPPC discrete tracks in 2011 and 2014.

## Validation and Tools

- [pddl-generators](https://github.com/AI-Planning/pddl-generators) - Collection of problem-instance generators for standard domains.
- [Planning-as-a-Service](https://github.com/AI-Planning/planning-as-a-service) - API server that exposes planners as an online service.
- [Planning.Domains Solver](https://solver.planning.domains) - Cloud solver endpoint used by the Planning.Domains editor.
- [PlanSys2](https://github.com/PlanSys2/ros2_planning_system) - ROS 2 planning system framework that embeds PDDL planners on robots.
- [planutils](https://github.com/AI-Planning/planutils) - Virtual environment for installing and running many planners from one CLI.
- [VAL](https://github.com/KCL-Planning/VAL) - The standard plan validation suite from KCL, including the Validate and Parser tools.

## Domain Collections

- [classical-domains](https://github.com/AI-Planning/classical-domains) - Curated collection of classical planning domains in PDDL.
- [pyRDDLGym](https://github.com/pyrddlgym-project/pyRDDLGym) - Python simulator and gym-environment generator for RDDL problems. A simulator, not a planner.
- [ipc2020-domains](https://github.com/panda-planner-dev/ipc2020-domains) - Hierarchical (HDDL) domains from the IPC 2020 HTN track.
- [pddl-examples](https://github.com/openplan-labs/pddl-examples) - Hand-written example domains plus a daily-synced mirror of the planning.domains classical collection.
- [pddl-instances](https://github.com/potassco/pddl-instances) - PDDL benchmark instances from the IPCs 1998-2014, organized by competition.
- [Planning.Domains API](https://api.planning.domains) - Programmatic JSON API over the planning.domains repository of domains, problems, and plans.

## Competitions

- [ICAPS Competitions](https://www.icaps-conference.org/competitions/) - Index of all International Planning Competitions and related ICAPS competitions.
- [IPC 2006 (IPC-5)](https://lpg.unibs.it/ipc-5/) - Historical IPC-5 site, where PDDL3 was introduced.
- [IPC 2008](https://ipc08.icaps-conference.org) - Historical deterministic-track site with the PDDL 3.1 resources.
- [IPC 2023](https://ipc2023.github.io) - Landing page linking all tracks of the 2023 International Planning Competition.
- [IPC 2023 Classical](https://ipc2023-classical.github.io) - Classical (deterministic) track of IPC 2023.
- [IPC 2023 HTN](https://ipc2023-htn.github.io) - Hierarchical planning track of IPC 2023.
- [IPC 2023 Numeric](https://ipc2023-numeric.github.io) - Numeric planning track of IPC 2023.
- [IPPC 2023](https://ataitler.github.io/IPPC2023/) - Probabilistic and reinforcement-learning track of IPC 2023, based on RDDL.

## Courses, Books and Papers

- [An Introduction to the Planning Domain Definition Language](https://link.springer.com/book/10.1007/978-3-031-01584-7) - The reference textbook on PDDL itself (Haslum, Lipovetzky, Magazzeni & Muise, 2019).
- [Automated Planning and Acting](https://projects.laas.fr/planning/) - Book site for Ghallab, Nau & Traverso (2016), with a free pre-publication PDF and lecture slides.
- [The Deterministic Part of IPC-4](https://arxiv.org/abs/1109.5663) - Survey of the IPC-4 deterministic track and its PDDL 2.2 benchmarks (Hoffmann & Edelkamp, JAIR 2005).
- [The Fast Downward Planning System](https://jair.org/index.php/jair/article/view/10457) - Architecture paper for Fast Downward (Helmert, JAIR 2006).

## Community

- [ICAPS](https://www.icaps-conference.org) - International Conference on Automated Planning and Scheduling, the planning community's home organization.
- [planning-list](https://groups.google.com/g/planning-list) - The planning community mailing list for announcements, CFPs, and discussion.
- [Planning.Domains](http://planning.domains) - Umbrella project behind the editor, solver, API, and education subsites.

## Contributing

Contributions welcome! Read the [contribution guidelines](CONTRIBUTING.md)
first. By participating you agree to the
[code of conduct](https://github.com/openplan-labs/.github/blob/main/CODE_OF_CONDUCT.md).
