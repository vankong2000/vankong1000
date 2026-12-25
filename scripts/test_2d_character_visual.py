from pathlib import Path
from playwright.sync_api import sync_playwright
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = Path("/tmp/oxygen-2d-character-library.png")

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--allow-file-access-from-files"])
    page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    page.goto((ROOT / "index.html").as_uri())
    page.evaluate("window.ready")
    result = page.evaluate("""() => {
      const canvas = document.querySelector('canvas');
      canvas.width = 1920; canvas.height = 1080;
      const ctx = canvas.getContext('2d');
      ctx.setTransform(1,0,0,1,0,0);
      ctx.fillStyle = '#f5f2ed'; ctx.fillRect(0,0,1920,1080);
      const people = window.OXYGEN_2D_CHARACTERS;
      for (let i=0;i<people.length;i++) {
        const col=i%10, row=Math.floor(i/10);
        const x=96+col*192, y=70+row*145;
        ctx.save(); ctx.fillStyle='#ffffff'; ctx.beginPath();
        ctx.roundRect(x-82,y-65,164,132,16); ctx.fill(); ctx.restore();
        drawOxygenCharacter2D(people[i].id,x,y,0.52,{}, "happy");
        ctx.save(); ctx.fillStyle='#29243b'; ctx.font='16px Arial'; ctx.textAlign='center';
        ctx.fillText(people[i].name,x,y+73); ctx.restore();
      }
      const pixels=ctx.getImageData(0,0,canvas.width,canvas.height).data;
      let changed=0, colors=new Set();
      for(let i=0;i<pixels.length;i+=64) {
        if(pixels[i]!==245 || pixels[i+1]!==242 || pixels[i+2]!==237) changed++;
        if(colors.size<1000) colors.add((pixels[i]<<16)|(pixels[i+1]<<8)|pixels[i+2]);
      }
      return {count:people.length, changed, colors:colors.size};
    }""")
    assert result["count"] == 70, result
    assert result["changed"] > 5000, result
    assert result["colors"] > 40, result
    page.locator("canvas").screenshot(path=str(OUT))
    browser.close()
print("2D_CHARACTER_VISUAL_SMOKE_OK", json.dumps(result))
