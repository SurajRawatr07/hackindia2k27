
package main

import (
	"encoding/json"
	"errors"
	"log"
	"net/http"
	"strconv"
	"sync"
	"time"
)

// Project represents a hackathon project.
type Project struct {
	ID        int       `json:"id"`
	Name      string    `json:"name"`
	Technology string   `json:"technology"`
	Score     int       `json:"score"`
	CreatedAt time.Time `json:"created_at"`
}

// Store interface defines project storage behavior.
type Store interface {
	Add(Project) (Project, error)
	GetAll() []Project
}

// MemoryStore implements Store using an in-memory map.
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

func (s *MemoryStore) Add(p Project) (Project, error) {
	if p.Name == "" {
		return Project{}, errors.New("project name is required")
	}

	if p.Score < 0 || p.Score > 100 {
		return Project{}, errors.New("score must be between 0 and 100")
	}

	s.mu.Lock()
	defer s.mu.Unlock()

	p.ID = s.nextID
	s.nextID++
	p.CreatedAt = time.Now()

	s.projects[p.ID] = p
	return p, nil
}

func (s *MemoryStore) GetAll() []Project {
	s.mu.RLock()
	defer s.mu.RUnlock()

	result := make([]Project, 0, len(s.projects))

	for _, project := range s.projects {
		result = append(result, project)
	}

	return result
}

// API handles HTTP requests.
type API struct {
	store Store
}

func NewAPI(store Store) *API {
	return &API{store: store}
}

func writeJSON(w http.ResponseWriter, status int, data any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)
	json.NewEncoder(w).Encode(data)
}

// Health endpoint.
func (a *API) health(w http.ResponseWriter, r *http.Request) {
	writeJSON(w, http.StatusOK, map[string]string{
		"status": "healthy",
		"service": "Hackathon Go API",
	})
}

// Create project endpoint.
func (a *API) createProject(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		writeJSON(w, http.StatusMethodNotAllowed,
			map[string]string{"error": "method not allowed"})
		return
	}

	r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
	defer r.Body.Close()

	var project Project

	decoder := json.NewDecoder(r.Body)
	decoder.DisallowUnknownFields()

	if err := decoder.Decode(&project); err != nil {
		writeJSON(w, http.StatusBadRequest,
			map[string]string{"error": "invalid JSON"})
		return
	}

	created, err := a.store.Add(project)
	if err != nil {
		writeJSON(w, http.StatusBadRequest,
			map[string]string{"error": err.Error()})
		return
	}

	writeJSON(w, http.StatusCreated, created)
}

// List projects endpoint.
func (a *API) listProjects(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodGet {
		writeJSON(w, http.StatusMethodNotAllowed,
			map[string]string{"error": "method not allowed"})
		return
	}

	writeJSON(w, http.StatusOK, a.store.GetAll())
}

// Background summary using goroutine and channel.
func (a *API) summary(w http.ResponseWriter, r *http.Request) {
	result := make(chan map[string]int, 1)

	go func() {
		projects := a.store.GetAll()

		total := len(projects)
		score := 0

		for _, p := range projects {
			score += p.Score
		}

		average := 0
		if total > 0 {
			average = score / total
		}

		result <- map[string]int{
			"total_projects": total,
			"average_score": average,
		}
	}()

	select {
	case data := <-result:
		writeJSON(w, http.StatusOK, data)
	case <-r.Context().Done():
		return
	}
}

func main() {
	store := NewMemoryStore()
	api := NewAPI(store)

	mux := http.NewServeMux()

	mux.HandleFunc("/health", api.health)
	mux.HandleFunc("/projects", func(w http.ResponseWriter, r *http.Request) {
		if r.Method == http.MethodPost {
			api.createProject(w, r)
			return
		}
		api.listProjects(w, r)
	})
	mux.HandleFunc("/summary", api.summary)

	port := 8080
	server := &http.Server{
		Addr:              ":" + strconv.Itoa(port),
		Handler:           mux,
		ReadHeaderTimeout: 5 * time.Second,
	}

	log.Printf("Go API running on http://localhost:%d", port)

	if err := server.ListenAndServe(); err != nil &&
		!errors.Is(err, http.ErrServerClosed) {
		log.Fatal(err)
	}
}
