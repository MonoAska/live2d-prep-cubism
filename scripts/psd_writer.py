"""Small PSD v1 writer. Flat stack of RGBA layers, no baked masks or effects."""
import json
import struct
from PIL import Image, ImageCms


def pack(fmt, *args):
    return struct.pack('>'+fmt, *args)


def block(data):
    return pack('I',len(data))+data


def fill_length(f, pos):
    end = f.tell()
    f.seek(pos)
    f.write(pack('I',end-pos-4))
    f.seek(end)


def record(layer, im, state):
    x,y = layer['x'],layer['y']
    w,h = im.size
    name = layer['id'].encode('ascii')
    pascal = bytes([len(name)])+name
    extra = bytes(8)+pascal+bytes(-len(pascal)%4)
    flags = 0 if state in layer.get('states',[state]) else 2
    channels = b''.join(pack('hI',i,w*h+2) for i in (-1,0,1,2))
    return (pack('iiiiH',y,x,y+h,x+w,4)+channels+b'8BIMnorm'
            +bytes([255,0,flags,0])+block(extra))


def export(data, images, out):
    w,h = data['size']
    layers = data['layers']
    state = data['states'][0]
    manifest = out.with_suffix('.layers.json')
    if out.suffix.lower() != '.psd' or out.exists() or manifest.exists():
        raise ValueError('Choose a fresh .psd and .layers.json output name')
    if 4*(w*h+sum(im.width*im.height for im in images.values()))+len(layers)*256 > 1_990_000_000:
        raise ValueError('Uncompressed output too large for this writer. Split the project.')
    merged = Image.new('RGBA',(w,h))
    for a in layers:
        if state in a.get('states',[state]):
            merged.alpha_composite(images[a['id']],(a['x'],a['y']))
    profile = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
    resource = b'8BIM'+pack('HH',1039,0)+block(profile)+bytes(len(profile)%2)
    header = (b'8BPS'+pack('H',1)+bytes(6)+pack('HIIHH',4,h,w,8,3)+block(b'')+block(resource))
    records = [record(a, images[a['id']], state) for a in layers]
    created_psd = False
    try:
        with out.open('x+b') as f:
            created_psd = True
            f.write(header)
            start = f.tell()
            f.write(bytes(8)+pack('h',-len(layers)))
            f.writelines(records)
            channels = f.tell()
            for a in layers:
                for band in 'ARGB':
                    f.write(bytes(2))
                    f.write(images[a['id']].getchannel(band).tobytes())
            pad = f.tell()%2
            if pad:
                f.write(b'\0')
            li_end = f.tell()
            fill_length(f,start+4)
            f.write(bytes(4))
            lm_end = f.tell()
            fill_length(f,start)
            f.write(bytes(2))
            # PSD merged color channels are matted against white.
            rgb = Image.new('RGB',(w,h),'white')
            rgb.paste(merged,mask=merged.getchannel('A'))
            for band in 'RGB':
                f.write(rgb.getchannel(band).tobytes())
            f.write(merged.getchannel('A').tobytes())
            end_pos = f.tell()
            if end_pos > 2_000_000_000:
                raise ValueError('PSD size limit exceeded')
            f.seek(0)
            if f.read(len(header)) != header:
                raise ValueError('Invalid header')
            if f.read(8) != pack('II', lm_end - start - 4, li_end - start - 8):
                raise ValueError('Invalid section lengths')
            if f.read(2) != pack('h',-len(layers)) or f.read(channels-start-10) != b''.join(records):
                raise ValueError('Layer records differ')
            for a in layers:
                im = images[a['id']]
                for band in 'ARGB':
                    if f.read(2)!=bytes(2) or f.read(im.width*im.height)!=im.getchannel(band).tobytes():
                        raise ValueError('Channel mismatch in '+a['id'])
            if pad and f.read(1) != b'\0':
                raise ValueError('Layer info padding mismatch')
            if f.read(4) != bytes(4):
                raise ValueError('Global layer mask mismatch')
            if f.read(2) != bytes(2) or end_pos - f.tell() != 4*w*h:
                raise ValueError('Merged image section mismatch')
    except Exception:
        if created_psd:
            out.unlink(missing_ok=True)
        raise
    created_manifest = False
    try:
        with manifest.open('x',encoding='utf-8') as f:
            created_manifest = True
            json.dump(data,f,ensure_ascii=False,indent=2)
    except Exception:
        if created_manifest:
            manifest.unlink(missing_ok=True)
        raise
    print(out, len(layers), 'layers verified. Set clip mappings in your editor.',manifest)
