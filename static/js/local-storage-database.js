// Minimal LocalStorageDatabase used by the client for dev/testing
console.log('local-storage-database loaded');

(function(window){
	class LocalStorageDatabase {
		constructor(key){
			this.key = key || 'localRecords';
			// ensure array exists
			if(!localStorage.getItem(this.key)) localStorage.setItem(this.key, JSON.stringify([]));
		}

		_all(){
			try{ return JSON.parse(localStorage.getItem(this.key)) || []; }catch(e){ return []; }
		}

		_save(arr){
			localStorage.setItem(this.key, JSON.stringify(arr));
		}

		// Return records between two ISO dates (inclusive)
		getDailyRecords(fromISO, toISO){
			const all = this._all();
			return all.filter(r => {
				try{
					return r.date >= fromISO && r.date <= toISO;
				}catch(e){ return false; }
			});
		}

		createDailyRecord(rec){
			const all = this._all();
			const id = (Date.now() + Math.floor(Math.random()*1000)).toString();
			const row = Object.assign({id:id}, rec);
			all.push(row);
			this._save(all);
			return row;
		}

		updateDailyRecord(id, updates){
			const all = this._all();
			let found = false;
			const newArr = all.map(r => {
				if(String(r.id) === String(id)){
					found = true;
					return Object.assign({}, r, updates);
				}
				return r;
			});
			this._save(newArr);
			return found;
		}
	}

	window.LocalStorageDatabase = LocalStorageDatabase;
})(window);
