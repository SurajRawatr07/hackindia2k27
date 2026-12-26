
package main

import (
	"encoding/json"
	"log"
	"net/http"
	"sync"
	"time"
)

type Project struct {
	ID        int       `json:"id"`
	Name      string    `json:"name"`
	Language  string    `json:"language"`
	Score     int       `json:"score"`
	CreatedAt time.Time `json:"created_at"`
}

type ProjectStore interface {
	Add(Project) Project
	GetAll() []Project
}

type MemoryStore struct {
	mu       sync.RWMutex
	projects map[int]Project
	nextID   int
}

func NewMemoryStore() *MemoryStore {
	return &MemoryStore{
		projects: make(map[int]Project),
		nextID:   1,
	}
}

func (s *MemoryStore) Add(p Project) Project {
	s.mu.Lock()
	defer s.mu.Unlock()

	p.ID = s.nextID
	s.nextID++
	p.CreatedAt = time.Now()
	s.projects[p.ID] = p

	return p
}

func (s *MemoryStore) GetAll() []Project {
	s.mu.RLock()
	defer s.mu.RUnlock()

	result := make([]Project, 0, len(s.projects))
	for _, p := range s.projects {
		result = append(result, p)
	}
	return result
}

type API struct {
	store ProjectStore
}

func (a *API) health(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(map[string]string{
		"status": "running",
		"language": "Go",
	})
}

func (a *API) createProject(w http.ResponseWriter, r *http.Request) {
	var p Project

	if err := json.NewDecoder(r.Body).Decode(&p); err != nil {
		http.Error(w, "Invalid JSON", http.StatusBadRequest)
		return
	}

	if p.Name == "" {
		http.Error(w, "Project name required", http.StatusBadRequest)
		return
	}

	created := a.store.Add(p)

	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(http.StatusCreated)
	json.NewEncoder(w).Encode(created)
}

func (a *API) listProjects(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(a.store.GetAll())
}

func (a *API) summary(w http.ResponseWriter, r *http.Request) {
	result := make(chan int, 1)

	go func() {
		result <- len(a.store.GetAll())
	}()

	count := <-result

	json.NewEncoder(w).Encode(map[string]int{
		"total_projects": count,
	})
}

func main() {
	store := NewMemoryStore()
	api := &API{store: store}

	http.HandleFunc("/health", api.health)
	http.HandleFunc("/projects", func(w http.ResponseWriter, r *http.Request) {
		if r.Method == http.MethodPost {
			api.createProject(w, r)
		} else if r.Method == http.MethodGet {
			api.listProjects(w, r)
		} else {
			http.Error(w, "Method not allowed", http.StatusMethodNotAllowed)
		}
	})
	http.HandleFunc("/summary", api.summary)

	log.Println("Go service running on port 8080")
	log.Fatal(http.ListenAndServe(":8080", nil))
}
