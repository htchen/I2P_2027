# Introduction to Programming (in Python)

*Python Programming through the Structure and Interpretation of Computer Programs*

**互動網站：** <https://htchen.github.io/I2P_2027/>。講義與練習題的互動版：不需安裝，直接在瀏覽器裡寫 Python 並立即檢查結果，抽象觀念配有可逐步播放的動態圖（目前提供 Week 01–16）。

## 課程定位

這門課不以介紹 Python 的各種語法及函式庫為主，而是以經典教科書《Structure and Interpretation of Computer Programs》（SICP）的精神，讓學生理解程式如何描述計算過程，以及如何透過抽象化管理複雜度。Python 是實現這些觀念的工具，而不是課程的最終目的。

教材以 UC Berkeley CS 61A 衍生的 [Composing Programs](https://www.composingprograms.com/3ed/)（第三版；尚未改寫的章節參考[第二版](https://composingprograms.com/pages/)）為基礎，它已將 SICP 的許多重要概念轉換成 Python 實作。本課程保留 SICP 的思想深度，但將實作與評量拆解成大量簡短而精準的 programming problems。

## 課程知識架構

| Part | 主題 | 內容 |
|---|---|---|
| I | Elements of Programming | Expressions, functions, control, computation |
| II | Abstraction with Functions | Recursion, higher-order functions, composition |
| III | Abstraction with Data | Sequences, trees, symbolic data, representation |
| IV | Modularity and State | Mutation, closures, objects, environment model |
| V | Programs as Data | Lazy evaluation, expressions, interpreters |

主要涵蓋 SICP 前三章，第四章選擇最具啟發性的 interpreter 概念。第五章的 register machines、compiler、garbage collection 不列為必修內容。

## 課程進度（草案）

| 週次 | Part | 主題 | 上機考試 | 教材 |
|---|---|---|---|---|
| [Week 01](week01/) | I | Expressions and Functions | — | [講義](week01/lectures/week01_lecture.md) · [範例](week01/examples/) · [練習](week01/practice/README.md) |
| [Week 02](week02/) | I | Conditional Computation | — | [講義](week02/lectures/week02_lecture.md) · [範例](week02/examples/) · [練習](week02/practice/README.md) · [Lab](week02/lab/week02_lab.md) |
| [Week 03](week03/) | I | Iteration | Exam 1（Week 01–02） | [講義](week03/lectures/week03_lecture.md) · [範例](week03/examples/) · [練習](week03/practice/README.md) |
| [Week 04](week04/) | II | Recursion | Exam 2（Week 03） | [講義](week04/lectures/week04_lecture.md) · [範例](week04/examples/) · [練習](week04/practice/README.md) |
| [Week 05](week05/) | II | Higher-Order Functions | Exam 3（Week 04） | [講義](week05/lectures/week05_lecture.md) · [範例](week05/examples/) · [練習](week05/practice/README.md) |
| [Week 06](week06/) | III | Data Abstraction | Exam 4（Week 05） | [講義](week06/lectures/week06_lecture.md) · [範例](week06/examples/) · [練習](week06/practice/README.md) |
| [Week 07](week07/) | III | Sequence Processing | — | [講義](week07/lectures/week07_lecture.md) · [範例](week07/examples/) · [練習](week07/practice/README.md) |
| [Week 08](week08/) | III | Tree Recursion | Exam 5（Week 06–07） | [講義](week08/lectures/week08_lecture.md) · [範例](week08/examples/) · [練習](week08/practice/README.md) |
| [Week 09](week09/) | III | Symbolic Computation | Exam 6（Week 08） | [講義](week09/lectures/week09_lecture.md) · [範例](week09/examples/) · [練習](week09/practice/README.md) |
| [Week 10](week10/) | IV | State and Mutation | Exam 7（Week 09） | [講義](week10/lectures/week10_lecture.md) · [範例](week10/examples/) · [練習](week10/practice/README.md) |
| [Week 11](week11/) | IV | Objects and Closures | — | [講義](week11/lectures/week11_lecture.md) · [範例](week11/examples/) · [練習](week11/practice/README.md) |
| [Week 12](week12/) | IV | Iterators and Generators | Exam 8（Week 10–11） | [講義](week12/lectures/week12_lecture.md) · [範例](week12/examples/) · [練習](week12/practice/README.md) |
| [Week 13](week13/) | V | Lazy Evaluation | — | [講義](week13/lectures/week13_lecture.md) · [範例](week13/examples/) · [練習](week13/practice/README.md) |
| [Week 14](week14/) | V | Interpretation of Programs I；週末[一日黑客松](#一日黑客松) | Exam 9（Week 12–13） | [講義](week14/lectures/week14_lecture.md) · [範例](week14/examples/) · [練習](week14/practice/README.md) |
| [Week 15](week15/) | V | Interpretation of Programs II | — | [講義](week15/lectures/week15_lecture.md) · [範例](week15/examples/) · [練習](week15/practice/README.md) |
| [Week 16](week16/) | — | Review | Exam 10（Week 14–15） | [講義](week16/lectures/week16_lecture.md) · [範例](week16/examples/) · [練習](week16/practice/README.md) |

## 一日黑客松

第十四週週末舉辦一日黑客松，主題是**自創新的程式語言**，當天一天內完成。

- 組隊參加，每隊最多 3 人。
- 鼓勵使用生成式 AI。
- 自由參加，不計分。
- 當天完成並上台分享成果的隊伍可加 1–5 分。

### 要繳交的三樣東西

黑客松鼓勵使用 AI，所以程式可以不是自己寫的。要自己負責的是另外兩件事：說清楚這個語言該做什麼，以及判斷寫出來的程式對不對。要得到加分，每隊在報告時一併繳交：

1. **一頁的語言規格**：程式長什麼樣子、每一種寫法是什麼意思，並附上至少五個範例程式和各自應有的結果。
2. **測試**：用來判斷實作對不對的一組程式和各自的預期結果，要能夠執行。除了一般的程式，也要有邊界情況，以及應該回報錯誤的程式。
3. **一個抓到的錯誤**：在 AI 寫的程式裡找到的一個錯誤：哪一個程式讓它現形、實際的結果是什麼、應該是什麼、怎麼修正。

### 分享與評分

1. **分群報告**：所有隊伍分成五群，五群同時進行、同時評分，每組報告 5–7 分鐘。
2. **決賽報告**：每群選出最好的兩組，共十組，各做 10 分鐘的報告。

評審除了看語言本身，也看上面三項做得如何，不看程式的長短。

## 每週資料夾

| 資料夾 | 內容 |
|---|---|
| `lectures/` | 講義：每週一份三小時的 lecture notes，含課堂練習與自我檢查題 |
| `examples/` | 可以直接執行的範例程式 |
| `lab/` | Lab 練習 |
| `practice/` | 練習題（不計分）：每題一個檔案，題目敘述在檔案開頭 |

講義、範例與練習題以英文撰寫，和上機考試使用的語言一致。練習題每週 16–21 題，分成和考試相同的四個難度，可不限次數練習，不列入成績。

第一次使用請先看 [SETUP.md](SETUP.md)：如何安裝 Python、執行範例，以及用 `python3 -m doctest` 檢查練習題。

## Assessment and Grading

The final grade is determined by ten hands-on programming examinations, each accounting for 10% of the final grade. Bonus points are available through an optional one-day hackathon.

- Each examination lasts 90 minutes and consists of four short programming problems.
- In every examination, at least one problem asks students to judge given code or to specify behaviour, rather than to write a program from a complete description: repairing a given program, finding an input that exposes an error, writing tests for a function, or reading a given program and then rewriting or extending it.
- Exams 8 and 10 are reading examinations: all four problems are about one program of 300–500 lines, which is published one week in advance.
- All submissions are automatically graded using an online judge system, with partial credit awarded based on test case performance.
- Depending on the number of enrolled students, examinations may be conducted in two separate sessions. Different but comparable sets of problems may be used across sessions, targeting the same learning objectives and comparable levels of difficulty.
- A substantial collection of ungraded programming exercises will be provided throughout the semester to help students develop their programming skills and prepare for the examinations.
- All examination problems are presented in English.
- Examinations are closed-book: no lecture notes, books, personal files, or websites may be opened. The examination computers are disconnected from external networks, so online search is not available.
- The use of generative AI tools is prohibited during examinations.
- There is no final project.
- An optional one-day team hackathon (up to three students per team) on creating a new programming language is held on the weekend of Week 14. The use of generative AI tools is encouraged during the hackathon. It is not graded, but teams that complete their language and give a 5–7 minute presentation on the day receive 1–5 bonus points. With its presentation, each team hands in a one-page specification of its language with examples, the tests that it used to judge the implementation, and one error in AI-written code that it caught. Presentations take place in five parallel groups, and the top two teams from each group give a 10-minute final presentation.

**Grading: Programming Examinations — 100%**

**Bonus: Week 14 Hackathon (optional) — 1–5 points**

### 考試題型

| 題目 | 難度 | 配分 | 預估時間 |
|---|---|---|---|
| Problem 1 | Fundamental：基本觀念與直接應用 | 2 | 10 分鐘 |
| Problem 2 | Standard：單一計算觀念的熟練應用 | 2 | 15 分鐘 |
| Problem 3 | Intermediate：需要適當的問題分解與抽象化 | 3 | 25 分鐘 |
| Problem 4 | Challenging：需要較深入的計算思維或觀念整合 | 3 | 30 分鐘 |
| — | 閱讀、除錯及檢查 | — | 10 分鐘 |
| **Total** | | **10** | **90 分鐘** |

每題依 weighted test case groups（Basic、General、Edge cases、Advanced）部分給分，同一組內逐筆測資計分。部分題目會限制實作方式，例如必須使用 recursion 或 higher-order functions，除了輸出結果之外也會檢查程式碼。

**不是每一題都是「照著規格寫出程式」。** 程式可以由 AI 產生，判斷程式對不對、說清楚程式該做什麼，仍然是人的工作。所以每次考試至少有一題是下面的題型之一：

| 題型 | 你要做的事 |
|---|---|
| Fix | 修正一支給定的程式 |
| Find and Fix | 找出讓給定的程式出錯的輸入，再修正它 |
| Write the Tests | 為一個沒有看到的函式寫測試：測試要能抓出各種寫錯的版本 |
| Read and Judge | 判斷幾個版本哪些正確；錯的版本要給出讓它出錯的輸入 |
| Read and Review | 判斷一個改過的版本和原版的結果是否永遠相同；不同的話給出一組輸入 |
| Read and Rewrite | 讀懂一個給定的函式，用指定的另一種做法重寫 |
| Read and Extend | 在一支給定的程式上加一個功能，原有的行為不能變 |

這些題型在練習題裡都練得到：每週的第 5 題是 Fix，第 10 題是 Find and Fix；Week 2–15 另有其他題型，排在第 16 題之後，題目名稱的開頭就是題型的名稱。

**Exam 8 與 Exam 10 是閱讀型考試。** 四題都針對同一份 300–500 行的程式。這份程式在考前一週公布，可以用任何方式先把它讀懂；考試時程式附在題目裡，其餘規則和其他考試相同。四題分別是使用這份程式、修正其中的一個錯、加一個功能、把其中一部分改寫成另一種做法。

考試時不能開啟任何資料（講義、書、自己的檔案、網站）；考場的電腦連不到外部網路，也不能搜尋。

## 核心原則

**Practice extensively. Assess frequently. Think computationally.**

學生平時可以不限次數地練習，沒有繳交作業的壓力，也不需要為了作業分數而尋求 AI 代寫。真正的評量是十次獨立完成的上機考試。
