<h1 align="center">
  <img src="https://github.com/DMOJ/online-judge/blob/master/logo.png?raw=true" width="120px">
  <br>
  DMOJ: Modern Online Judge
</h1>
<p align="center">
  <a href="https://github.com/DMOJ/online-judge/actions?query=workflow%3Abuild">
    <img alt="Build Status" src="https://img.shields.io/github/actions/workflow/status/DMOJ/online-judge/build.yml?branch=master"/>
  </a>
  <a href="LICENSE.md">
    <img alt="License" src="https://img.shields.io/github/license/DMOJ/online-judge"/>
  </a>
  <a href="https://dmoj.ca/about/discord/">
    <img src="https://img.shields.io/discord/677340492651954177?color=%237289DA&label=Discord"/>
  </a>
</p>

A modern open-source online judge and contest platform system. It has been used to host thousands of competitions, including several national olympiads.

See it live at [dmoj.ca](https://dmoj.ca/)!

## Features

* [Support for over **60 language runtimes**](https://github.com/DMOJ/judge-server#supported-platforms-and-runtimes)
* Highly robust judging system:
   * Supports **interactive** and **signature-graded** tasks
   * Supports **runtime data generators** and **custom output validators**
   * Specifying **per-language resource limits**
   * Capable of scaling to hundreds of judging servers
* Extremely configurable contest system:
   * Supports ICPC/IOI/AtCoder/ECOO formats out-of-the-box
   * **System testing** supported
   * **Hidden scoreboards** and **virtual participation**
   * [Elo-MMR](https://arxiv.org/abs/2101.00400)-style **rating**
   * **Plagiarism detection** via [Stanford MOSS](https://theory.stanford.edu/~aiken/moss/)
   * Restricting contest access to particular organizations or users
* Rich problem statements, with support for **LaTeX math and diagrams**
   * Automatic **PDF generation** for easy distribution
   * Built-in support for **editorials**
* **Live updates** for submissions
* Internationalized site interface
* Home page blog and activity stream
* Fine-grained permission control for staff
* OAuth login with Google, Facebook, and Github
* Two-factor authentication support

## Installation

Check out the install documentation at [docs.dmoj.ca](https://docs.dmoj.ca/#/site/installation). Feel free to reach out to us on [Discord](https://dmoj.ca/about/discord/) if you have any questions.

## Screenshots

### Sleek problem statements
Problems are written in Markdown, with LaTeX-enabled math and figures, as well as syntax highlighting. Problem statements can be saved to PDF for ease of distribution to contestants.

![Problem page with a statement that has formulas and a drawing of a tree, next to its limits, author and judges](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/problem.png)

### Submit in over 60 languages
Contestants may submit in over 60 programming languages with syntax highlighting. Problem authors can restrict problems to specific languages, and set language-specific resource limits.

![Submission form with C++ code in the editor and the list of languages open](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/submit.png)

### Live submission status
Submission pages feature live updates, and submissions may be aborted by both submission authors and administrators. Compilation errors and warnings for a number of languages feature color highlighting.

![Submission that is being judged, with a colored compiler warning and the results of two batches of test cases](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/submission.png)

Global, per-problem, and per-contest submission lists are live-updating, and can be filtered by status and language.

![List of all submissions filtered to C++17, with a pie chart of their results](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/submissions.png)

### Extensible contest system
Contests feature an optional rating system, and can be configured to run in any timeframe. Users are also able to participate virtually after the contest ends. ICPC, IOI, AtCoder, and ECOO contest formats are supported out-of-the-box, and new formats can be added with custom code.

![Rankings of a contest, with the rating of each user and the points, penalties and time for each problem](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/contest-rankings.png)

Contests may be limited to particular organizations, or require access codes to join. Hidden scoreboards are supported. The contest system integrates with [Stanford MOSS](https://theory.stanford.edu/~aiken/moss/) to provide plagiarism checking.
Editorial support is built-in, and editorials are automatically published once a contest ends.

### Home page blog and activity stream

Announcements from administrators, ongoing contests, recent comments and new problems are easily accessible from the home page.

![Home page with news, an ongoing contest, recent comments and new problems](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/home.png)

### Internationalized interface
Use the site in whatever language you're most comfortable in &mdash; visit [translate.dmoj.ca](https://translate.dmoj.ca/) to check the translation status of your preferred language. Problem authors can provide statements in multiple languages, and DMOJ will display the most relevant one to a reader.

![List of all submissions in Simplified Chinese](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/submissions-chinese.png)

### Highly featured administration interface
The DMOJ admin interface is highly versatile, and can be efficiently used for anything from managing users to authoring problem statements.

![Problem in the administration interface, with its settings and the editor for the statement](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/problem-admin.png)

![Dashboard of the administration interface, with everything that can be managed and recent actions](https://static.dmoj.ca/data/_other/readme/0d6c10ef33cd/admin-dashboard.png)

## Supported languages

Check out [**DMOJ/judge-server**](https://github.com/DMOJ/judge-server) for all 60+ supported languages and more judging backend details.

Supported languages include:
* C++ 11/14/17/20/23 (GCC and Clang)
* C 99/11/23
* Java 8/25
* Python 2/3
* PyPy 2/3
* Pascal
* Mono C#/F#/VB
