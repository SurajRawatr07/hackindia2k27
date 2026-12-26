use std::env;
use std::fs;
use std::io::{self, Write};
use std::path::Path;

trait NoteManager {
    fn add(&self, note: &str) -> Result<(), String>;
    fn list(&self) -> Result<(), String>;
    fn done(&self, id: usize) -> Result<(), String>;
}

struct NotesApp {
    file: String,
}

impl NotesApp {
    fn new(file: &str) -> Self {
        Self {
            file: file.to_string(),
        }
    }

    fn read_notes(&self) -> Result<Vec<String>, String> {
        if !Path::new(&self.file).exists() {
            return Ok(Vec::new());
        }

        let content = fs::read_to_string(&self.file)
            .map_err(|error| error.to_string())?;

        Ok(content.lines().map(String::from).collect())
    }

    fn save_notes(&self, notes: &[String]) -> Result<(), String> {
        fs::write(&self.file, notes.join("\n"))
            .map_err(|error| error.to_string())
    }
}

impl NoteManager for NotesApp {
    fn add(&self, note: &str) -> Result<(), String> {
        let mut notes = self.read_notes()?;
        notes.push(format!("[ ] {}", note));
        self.save_notes(&notes)?;
        println!("Note added successfully.");
        Ok(())
    }

    fn list(&self) -> Result<(), String> {
        let notes = self.read_notes()?;

        if notes.is_empty() {
            println!("No notes found.");
        } else {
            for (index, note) in notes.iter().enumerate() {
                println!("{}. {}", index + 1, note);
            }
        }

        Ok(())
    }

    fn done(&self, id: usize) -> Result<(), String> {
        let mut notes = self.read_notes()?;

        if id == 0 || id > notes.len() {
            return Err("Invalid note ID.".to_string());
        }

        let note = &mut notes[id - 1];

        if note.starts_with("[ ]") {
            *note = note.replacen("[ ]", "[x]", 1);
        }

        self.save_notes(&notes)?;
        println!("Note marked as completed.");
        Ok(())
    }
}

fn print_help() {
    println!("Rust Notes CLI");
    println!("Commands:");
    println!("  add <text>   Add a note");
    println!("  list         Show all notes");
    println!("  done <id>    Complete a note");
    println!("  help         Show help");
}

fn run() -> Result<(), String> {
    let args: Vec<String> = env::args().skip(1).collect();
    let app = NotesApp::new("notes.txt");

    match args.first().map(String::as_str) {
        Some("add") => {
            let note = args.get(1..)
                .unwrap_or(&[])
                .join(" ");

            if note.trim().is_empty() {
                return Err("Please provide note text.".to_string());
            }

            app.add(&note)?;
        }

        Some("list") => app.list()?,

        Some("done") => {
            let id = args.get(1)
                .ok_or("Please provide a note ID.")?
                .parse::<usize>()
                .map_err(|_| "Note ID must be a number.")?;

            app.done(id)?;
        }

        Some("help") | None => print_help(),

        Some(command) => {
            return Err(format!("Unknown command: {}", command));
        }
    }

    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("Error: {}", error);
        std::process::exit(1);
    }

    // Flush standard output.
    let _ = io::stdout().flush();
}
