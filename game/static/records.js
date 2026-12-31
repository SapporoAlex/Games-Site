// The player's records, kept as JSON in their own browser (localStorage).
// Nothing is sent to the server, so a restart or a new deploy can't wipe them.
const HamsterRecords = (() => {
    const KEY = 'hamster-games-records';

    function all() {
        try {
            const saved = JSON.parse(localStorage.getItem(KEY)) || {};
            return Object.fromEntries(Object.entries(saved).filter(([, value]) => Number.isFinite(value)));
        } catch (error) {
            return {};
        }
    }

    function update(name, change) {
        const records = all();
        records[name] = change(records[name]);
        try {
            localStorage.setItem(KEY, JSON.stringify(records));
        } catch (error) {
            console.warn('Could not save the record:', error); // storage is off or full: the game still works
        }
    }

    return {
        all,
        addWin: name => update(name, old => (old || 0) + 1),
        keepHighest: (name, value) => update(name, old => old === undefined ? value : Math.max(old, value)),
        keepLowest: (name, value) => update(name, old => old === undefined ? value : Math.min(old, value)),
    };
})();
